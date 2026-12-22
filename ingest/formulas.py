"""Read the formulas docling could not decode.

docling leaves `<!-- formula-not-decoded -->` in the Markdown for each formula it
sees but can't read, and its JSON output gives that formula's page and position.
This stage crops each one out of the PDF, has Claude transcribe the picture to
LaTeX, and puts `$$ ... $$` where the marker was. Unsure readings are filled in
but listed for a person to check.
"""
from __future__ import annotations

import base64
import json
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from pathlib import Path

from valact.clients import get_anthropic_client
from valact.settings import ANTHROPIC_MODEL, LIGHT_EFFORT

MARKER = "<!-- formula-not-decoded -->"
FORMULA_MAX_TOKENS = 4000
PDFIUM_SPEC = "pypdfium2==5.0.0"
PILLOW_SPEC = "pillow==11.3.0"


@dataclass
class Formula:
    index: int
    page: int  # 1-based PDF page
    latex: str
    sure: bool
    note: str = ""
    definitions: str = ""  # docling sometimes swallows the list under a formula


def unread_formulas(doc_json: dict) -> tuple[list[dict], list[dict]]:
    """Page and bounding box of each formula docling could not read, in order.

    Returns (marked, unmarked). docling only leaves a marker when the PDF had some
    text under the formula; one drawn as a picture is dropped without a trace.
    """
    marked, unmarked = [], []
    for item in doc_json.get("texts", []):
        if item.get("label") == "formula" and not item.get("text") and item.get("prov"):
            prov = item["prov"][0]
            box = {"page": prov["page_no"], "bbox": prov["bbox"]}
            (marked if item.get("orig") else unmarked).append(box)
    return marked, unmarked


# Runs in its own uv environment, like docling, so the app's pins stay untouched.
_CROP_SCRIPT = """
import json, sys
import pypdfium2 as pdfium
pdf = pdfium.PdfDocument(sys.argv[1])
scale = 3
for i, box in enumerate(json.load(open(sys.argv[2]))):
    page = pdf[box["page"] - 1]
    w, h = page.get_size()
    b = box["bbox"]
    top, bottom = (h - b["t"], h - b["b"]) if b["coord_origin"] == "BOTTOMLEFT" else (b["t"], b["b"])
    image = page.render(scale=scale).to_pil().convert("RGB")
    def crop(l, t, r, bt):
        return image.crop([int(v * scale) for v in (max(l, 0), max(t, 0), min(r, w), min(bt, h))])
    crop(b["l"] - 12, top - 8, b["r"] + 12, bottom + 8).save(f"{sys.argv[3]}/{i}_formula.png")
    crop(0, top - 70, w, bottom + 70).save(f"{sys.argv[3]}/{i}_around.png")
"""


def crop_formulas(pdf_path: Path, boxes: list[dict], out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    boxes_file = out_dir / "boxes.json"
    boxes_file.write_text(json.dumps(boxes), encoding="utf-8")
    proc = subprocess.run(
        [
            "uv", "run", "--no-project", "--isolated", "--python", "3.12",
            "--with", PDFIUM_SPEC, "--with", PILLOW_SPEC,
            "python", "-c", _CROP_SCRIPT,
            str(Path(pdf_path).resolve()), str(boxes_file.resolve()), str(out_dir.resolve()),
        ],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"formula crop failed: {proc.stderr[-1000:]}")


_INSTRUCTION = """The first image is one formula cropped from an actuarial or regulatory PDF. The second shows the same formula with the page around it. The text before and after it in the converted document is below, to help with symbol names only.

<before>{before}</before>
<after>{after}</after>

Transcribe the formula in the first image to LaTeX exactly as printed. Do not correct, simplify or complete it, even if it looks wrong. If the first image cuts off part of the formula, use the second image for the rest, unless <after> already starts with it. Leave out any surrounding prose, bullets and equation numbers. Put words in \\text{{...}}.

If the first image also holds a list defining the symbols, and <after> does not already have it, copy that list word for word into <definitions> as Markdown bullets like "- $symbol$ = meaning". Ignore cut-off lines, neighbouring sentences and a lone "where". Most formulas have no such list.

Reply in exactly this form:
<latex>the formula, without $ signs</latex>
<definitions>usually empty</definitions>
<sure>yes or no</sure>
<note>if no, what you could not read clearly; otherwise empty</note>"""


def _image(path: Path) -> dict:
    data = base64.standard_b64encode(path.read_bytes()).decode("utf-8")
    return {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": data}}


def _tag(name: str, text: str) -> str:
    match = re.search(rf"<{name}>(.*?)</{name}>", text, re.S)
    return match.group(1).strip() if match else ""


def _read_one(index: int, page: int, crops: Path, before: str, after: str) -> Formula:
    resp = get_anthropic_client().messages.create(
        model=ANTHROPIC_MODEL,
        max_tokens=FORMULA_MAX_TOKENS,
        extra_body=LIGHT_EFFORT,
        messages=[
            {
                "role": "user",
                "content": [
                    _image(crops / f"{index}_formula.png"),
                    _image(crops / f"{index}_around.png"),
                    {"type": "text", "text": _INSTRUCTION.format(before=before, after=after)},
                ],
            }
        ],
    )
    raw = "".join(b.text for b in resp.content if getattr(b, "type", None) == "text")
    latex = _tag("latex", raw).strip("$ \n")
    if not latex:
        return Formula(index, page, "", False, "no formula returned")
    return Formula(
        index,
        page,
        latex,
        _tag("sure", raw).lower() == "yes",
        _tag("note", raw),
        _tag("definitions", raw),
    )


def read_formulas(
    md_text: str, pdf_path: Path, boxes: list[dict], crops_dir: Path | None = None
) -> list[Formula]:
    parts = md_text.split(MARKER)
    if len(parts) - 1 != len(boxes):
        raise RuntimeError(
            f"{len(parts) - 1} formula marker(s) but {len(boxes)} location(s); "
            "re-run the convert stage"
        )
    if not boxes:
        return []
    with tempfile.TemporaryDirectory() as tmp:
        crops = Path(crops_dir or tmp)
        crop_formulas(pdf_path, boxes, crops)
        with ThreadPoolExecutor(4) as pool:
            return list(
                pool.map(
                    lambda i: _read_one(
                        i, boxes[i]["page"], crops, parts[i][-500:], parts[i + 1][:500]
                    ),
                    range(len(boxes)),
                )
            )


def fill_formulas(md_text: str, formulas: list[Formula]) -> str:
    """Replace each marker with its formula. A formula with no reading keeps its marker."""
    parts = md_text.split(MARKER)
    out = parts[0]
    for formula, part in zip(formulas, parts[1:], strict=True):
        block = f"$$\n{formula.latex}\n$$" if formula.latex else MARKER
        if formula.definitions:
            block += f"\n\n{formula.definitions}"
        out += block + part
    return out


def save_boxes(doc_json: dict, path: Path) -> None:
    marked, unmarked = unread_formulas(doc_json)
    path.write_text(json.dumps({"marked": marked, "unmarked": unmarked}), encoding="utf-8")


def save_report(formulas: list[Formula], path: Path) -> None:
    path.write_text(
        json.dumps([asdict(f) for f in formulas], indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
