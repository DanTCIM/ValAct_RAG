# Ingest runbook

Quick reference for adding new PDFs to the RAG vector DB.

## TL;DR

```bash
# 1. Drop PDF(s) here in data/inbox/

# 2. Scaffold the manifest (Claude proposes categories; you confirm)
uv run python -m ingest.add_doc scaffold --suggest

# 3. Open data/inbox/manifest.csv and fill in the `url` column

# 4. Run the full pipeline
uv run python -m ingest.add_doc run
```

That's it. Seven stages run per PDF: docling convert (local) → Claude reads formulas docling could not → Claude lint+safe-fix → Claude summary → JSON manifests → embed+upsert → move PDF to `data/pdf/{collection}/`.

## Variations

**Skip Claude's category suggestion** — fill `collection` yourself:
```bash
uv run python -m ingest.add_doc scaffold     # blank collection column
```

**Auto-accept high-confidence suggestions**:
```bash
uv run python -m ingest.add_doc scaffold --suggest --auto-accept-above 0.85
```

**Single PDF outside the inbox flow**:
```bash
uv run python -m ingest.add_doc one \
  --pdf /path/X.pdf --collection SAP --url "https://..."
```

**Skip the URL** (consistency check will warn):
```bash
uv run python -m ingest.add_doc run --allow-missing-urls
```

**Re-run a PDF from scratch** (ignores checkpoints):
```bash
uv run python -m ingest.add_doc one --pdf data/pdf/{collection}/X.pdf \
  --collection {collection} --url "..." --purge
```

## What to spot-check after a run

1. **Batch summary** at end of `run` output — every row should say `[OK]`.
2. **Lint report** at `.add_doc_state/{stem}_review.json` — Claude flags MD/PDF discrepancies. The `auto_safe: true` ones were applied automatically (see `_review.diff` for what changed). The `auto_safe: false` ones need your eyes — typically broken tables, wrong numbers, OCR misreads. Fix in `data/md/{collection}/{stem}.md`, then re-run with `--purge`.
3. **summary.json** — confirm the entry for the new PDF looks right.
4. **Streamlit query** — `uv run streamlit run Valuation_search.py`, filter to the new collection, ask a question the doc would answer.

## File layout

- `data/inbox/` — drop zone (this folder). PDFs are moved out after success.
- `data/inbox/manifest.csv` — per-PDF row: `pdf,collection,url`.
- `data/inbox/last_run.log` — per-row status from the last `run`.
- `data/md/{collection}/` — converted Markdown (source of truth for embeddings).
- `data/pdf/{collection}/` — final PDF home.
- `data/summary.json` — per-doc Claude summaries (Title/Publisher/Purpose/Key Points/Implications).
- `data/document_list.json` — per-collection file listing, rebuilt from `data/pdf/` each run.
- `data/document_link.json` — `{pdf_filename: source_url}` for the UI.
- `data/parents/{collection}.jsonl` — sidecar parent blocks for context expansion.
- `.add_doc_state/{stem}.json` — per-PDF checkpoint; safe to `rm` to force a full re-run.

## Code map (when something needs changing)

- `ingest/add_doc.py` — CLI orchestrator. The seven `_stage_*` functions are the pipeline stages.
- `ingest/pdf2md.py` — local PDF → Markdown via docling (no API key), run in an isolated `uv run --with docling==…` env so it never touches the app's pins.
- `ingest/formulas.py` — crops each formula docling marked as unread, has Claude transcribe it to LaTeX, and prints `CHECK` lines for unsure ones and for formulas drawn as pictures (add those by hand).
- `ingest/md_review.py` — Claude lint + safe-fix.
- `ingest/summarize.py` — Claude summary generator.
- `ingest/classify.py` — optional category suggester (uses Anthropic PDF input).
- `ingest/manifest.py` — `document_list.json` + `document_link.json` updaters.
- `ingest/inbox.py` — manifest CSV IO + per-PDF checkpoint state.
- `ingest/run.py` — the underlying chunk/embed/upsert pipeline (reused, not re-implemented).
- `valact/settings.py` — collections list, model names, paths, Pinecone index.

## Common gotchas

- **No MathPix** (retired 2026-10-15). docling extracts equations as plain text, not LaTeX, and can miss headings drawn as graphics — check the lint report and the MD closely.
- **Collection must be one of the 12** in `valact/settings.py` `COLLECTIONS`. Typos will be rejected at run time.
- **`run` won't process a row with empty `collection`** — fill it in the CSV.
- **URLs aren't auto-detected.** If you don't supply one, pass `--allow-missing-urls`.
- **Very large documents skip the lint** (over 350,000 tokens, very roughly 100 PDF pages), because a 300-page document costs dollars to review. The run prints the size and estimated cost. Add `--review-large` to review it anyway; if the document is already embedded, use `--purge --review-large`.
- **Lint can have false positives** — review the report before trusting it. Claude flags issues it *thinks* exist; verify against the PDF.
