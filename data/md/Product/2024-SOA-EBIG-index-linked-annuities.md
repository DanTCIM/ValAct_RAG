## Equity-Based Insurance Guarantee Webcast Series: The Challenges of Managing Indexed-Linked Annuities

Moderator: Kannoo Ravindran (Ravi), PhD

Presenters: Nicholas Carbo, FSA, MAAA Grace Chang, FSA, MAAA

June 17, 2024

<!-- image -->

<!-- image -->

## SOA Antitrust Compliance Guidelines

Active participation in the Society of Actuaries is an important aspect of membership. While the positive contributions of professional societies and associations are well-recognized and encouraged, association activities are vulnerable to close antitrust scrutiny. By their very nature, associations bring together industry competitors and other market participants.

The United States antitrust laws aim to protect consumers by preserving the free economy and prohibiting anti-competitive business practices; they promote competition. There are both state and federal antitrust laws, although state antitrust laws closely follow federal law. The Sherman Act, is the primary U.S. antitrust law pertaining to association activities. The Sherman Act prohibits every contract, combination or conspiracy that places an unreasonable restraint on trade. There are, however, some activities that are illegal under all circumstances, such as price fixing, market allocation and collusive bidding.

There is no safe harbor under the antitrust law for professional association activities. Therefore, association meeting participants should refrain from discussing any activity that could potentially be construed as having an anti-competitive effect. Discussions relating to product or service pricing, market allocations, membership restrictions, product standardization or other conditions on trade could arguably be perceived as a restraint on trade and may expose the SOA and its members to antitrust enforcement procedures.

While participating in all SOA in person meetings, webinars, teleconferences or side discussions, you should avoid discussing competitively sensitive information with competitors and follow these guidelines:

- -Do not discuss prices for services or products or anything else that might affect prices
- -Do not discuss what you or other entities plan to do in a particular geographic or product markets or with particular customers.
- -Do not speak on behalf of the SOA or any of its committees unless specifically authorized to do so.
- -Do leave a meeting where any anticompetitive pricing or market allocation discussion occurs.
- -Do alert SOA staff and/or legal counsel to any concerning discussions
- -Do consult with legal counsel before raising any matter or making a statement that may involve competitively sensitive information.

Adherence to these guidelines involves not only avoidance of antitrust violations, but avoidance of behavior which might be so construed. These guidelines only provide an overview of prohibited activities. SOA legal counsel reviews meeting agenda and materials as deemed appropriate and any discussion that departs from the formal agenda should be scrutinized carefully. Antitrust compliance is everyone's responsibility; however, please seek legal counsel if you have any questions or concerns.

<!-- image -->

## Presentation Disclaimer

Presentations are intended for educational purposes only and do not replace independent professional judgment. Statements of fact and opinions expressed are those of the participants individually and, unless expressly stated to the contrary, are not the opinion or position of the Society of Actuaries, its cosponsors or its committees. The Society of Actuaries does not endorse or approve, and assumes no responsibility for, the content, accuracy or completeness of the information presented. Attendees should note that the sessions are audio-recorded and may be published in various media, including print, audio and video formats without further notice.

<!-- image -->

## Contract Value Illustration

A recap of crediting strategy designs

<!-- image -->

<!-- image -->

## Contract Value Illustration

An insurer's perspective

## FIA with cap

- 1) Option budget
- 2) Long position (buying) on an ATM call
- 3) Short position (selling) on an OTM call

<!-- image -->

<!-- image -->

<!-- image -->

## RILA with buffer and cap

- 1) Option budget
- 2) Long position (buying) on an ATM call
- 3) Short position (selling) on an OTM put
- 4) Short position (selling) on an OTM call

<!-- image -->

<!-- image -->

## Current Reserving Methods

|                         | FIA      | RILA     |
|-------------------------|----------|----------|
| US GAAP - Base Contract | F133     | F133     |
| US GAAP - GMxB          | LDTI MRB | LDTI MRB |
| Statutory               | AG33/35  | VM-21    |

VM-22, principle-based reserving for non-variable annuities, is currently in development and is scheduled to be effective 1/1/2029

<!-- image -->

## GAAP Reserving

Consistent valuation methods between FIA and RILA with minor differences in definitions

## Base Contract

Base contract is valued under FAS 133 Fixed account portion is valued under FAS 97 for most companies

<!-- image -->

## F133 Reserve

-  VED = PV of Excess Benefits
-  Host = PV of Guaranteed Benefits
-  VED + Host = Premium at issue

|                                    | FIA                         | RILA                 |
|------------------------------------|-----------------------------|----------------------|
| Guaranteed Benefits Definition     | MAX(GMCSV, Premium Inforce) | Premium Inforce      |
| Value of Embedded Derivative (VED) | Positive only               | Positive or negative |

<!-- image -->

## GMxB Riders

-  For GLWB, GMDB riders, companies calculate Market Risk Benefits (MRB)
-  MRB is a risk neutral fair value of the rider

|                           | F133                           | MRB                       |
|---------------------------|--------------------------------|---------------------------|
| Scenario                  | Usually deterministic          | Risk neutral stochastic   |
| Indexed Fund Value Growth | Usually grows at option budget | Growth driven by scenario |

## GAAP Valuation Practices and Considerations

Milliman May 2021 survey results

| Survey Questions                                                                                                                | Responses                                                                                                                                                                                                                                                                                                                                            |
|---------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Do you separate out the fixed AV and reserve it separately under F97, or is the entire contract handled on an integrated basis? | Most participants said that they reserve for fixed AV under FAS 97, holding the account value as the fixed account reserve.                                                                                                                                                                                                                          |
| Do you calculate Host and VED on a seriatim or cohort basis?                                                                    | Half of the participants said that they calculate Host at the cohort level. The remaining participants said that they calculate the Host at a seriatim level or at the policy-index strategy level. Almost all participants said that they calculate VED on a seriatim basis.                                                                        |
| Do you lock the Host IRR at issue or dynamically recalculate it?                                                                | All companies that calculate Host at the cohort level also said they update the Host IRR at each valuation date and calculate the Host to be consistent. Most participants that calculate Host at the seriatim level, lock in their IRR at inception.                                                                                                |
| What are the advantages / disadvantages of doing Host, VED and MRB at cohort level vs contract level?                           | For most participants, the choice of seriatim vs cohort was driven by valuation system capabilities than by theoretical preference. For those companies that calculate seriatim Host values, one key advantage is that history data does not need to be gathered or retained, thus simplifying the valuation process and reducing the risk of error. |

<!-- image -->

## GAAP Valuation Practices and Considerations

Milliman May 2021 survey results (cont.)

| Survey Questions                                                                                                                                                                 | Responses                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| What do you intend to use as the option budget for your MRBs? How do you reconcile this with the option budget used for base contract VED and Host?                              | Mixed responses from participants - some intend to align the option budget assumption while others intend to use different assumptions.                                                                                                                                                                                                                                                                                                                                  |
| Do you do random GLWB election in modeling election points? If yes, do you anticipate that the MRB calculation will use the same election point as the VED and Host calculation? | Most participants said that they use a cohort methodology, modeling each policy several times, each with a different election point based on an assumed distribution of GLWB elections. Some of these companies do not model the GMxB when calculating VED and Host but apply the cohort methodology for purposes of SOP03-1 valuation. One of these companies said that they do not do random election for VED and Host calculations but do so for SOP03-1 calculation. |
| If you can start with a clean slate, how would you value the base contract and MRB?                                                                                              | Some said that account value, or account value less VED, as the Host and current market value of option as VED would be ideal.                                                                                                                                                                                                                                                                                                                                           |
| What are your most important considerations when deciding on methodology - operational efficiency, ease of analysis and explanation, volatility of earnings etc.?                | Mixed responses from participants - some said controlling volatility, some said that operational efficiency is number one, followed by ease of analysis and explanation. Broadly, our sense was that the overwhelming driver at most companies was the methodology provided by their valuation system.                                                                                                                                                                   |

<!-- image -->

## Statutory Reserving

RILA utilizes VA PBR framework while FIA utilizes a prescriptive, rules-based paradigm

<!-- image -->

<!-- image -->

## FIA

Actuarial Guideline (AG) 33/35 provides guidance on statutory reserving

-  Guaranteed policyholder benefit streams and contract charges are projected deterministically using prescribed mortality rates under possible elective policyholder behavior scenarios
-  Reserve equal to the greatest present value of guaranteed benefits the policyholder may elect, regardless of the likelihood
- → GLWB feature leads to higher reserves given that reserves reflect the worst-case utilization scenario
-  Accounting for assets and for liabilities are delinked. Reserve determination includes a cash value floor, while the options that hedge index appreciation do no have similar limitations.

## Expected Changes for FIA Statutory Reserving

The proposed PBR framework for non-variable annuities (VM-22) has been exposed but is still in active development

|                             | Existing Framework                                           | Proposed Framework (VM-22)                                                                                                                                                                          |
|-----------------------------|--------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Overall approach            |  Rules-based  Worst-case scenario  Prescribed assumptions |  Principles-based  Stochastic, with CTE 70 metric  Prudent estimate assumptions                                                                                                                  |
| Guidance                    | VM-A, VM-C (AG33 / CARVM, AG35 etc.), VM-V                   | VM-22 July 2023 Exposure Draft                                                                                                                                                                      |
| Applicability               | All policies                                                 | Prospective only (for now)                                                                                                                                                                          |
| Calculation granularity     | Seriatim                                                     | By Reserving Categories                                                                                                                                                                             |
| Economic Scenarios          | N/A                                                          | Stochastic real-world scenarios - GOES currently under development (to be used for all PBR)                                                                                                         |
| ALM modeling                | N/A                                                          |  Leverages VM-20 general account treatment  Alternative Investment Strategy guardrail is still an open item  Includes guidance for hedge modeling and hedge error for index credit hedge payoffs |
| Floor /prescribed component | Cash value                                                   |  Cash value  Add-on amount based on a Standard Projection Amount that uses prescribed assumptions (an open item)                                                                                  |
| Effective date              | N/A                                                          | • 1/1/2026 (optional), 1/1/2029 (mandatory)                                                                                                                                                         |

<!-- image -->

## Statutory Valuation Practices and Considerations

Milliman April 2022 survey results

| Survey Questions                                                                           | Responses                                                                                                                                                                                                                                                                                                                                                                                                  |
|--------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Which statutory reserving method do you used?                                              | Most participants said that they use VM-21 to calculate statutory reserves. A few participants offering a ROP GMDB as the only guarantee in their RILA contracts said that they use VM-21's alternative method for statutory reserving.                                                                                                                                                                    |
| Do you aggregate VA and RILA statutory reserves for VM- 21 reporting?                      | Most participants with significant VA business said that they aggregate their VA and RILA when calculating the VM-21 reserves.                                                                                                                                                                                                                                                                             |
| What balance do you use as the initial asset position in the projection model?             | For participants that reserve under Section 3 of VM-21, over half of them said they use the prior quarter reserve as their initial asset position. The remaining participants said that they use the cash surrender value as of the valuation date as the initial asset position.                                                                                                                          |
| What do you intend to use as the option budget in your VM-21 projections?                  | For modeling purposes, most participants said that they use the asset earned rate less a target spread as the option budget.                                                                                                                                                                                                                                                                               |
| How do you reflect equity market movement throughout the index terms in the interim value? | There are two types of equity adjustment:  Market Value of Option ("MVO") adjustment: the equity adjustment is equal to the current market value of options less the linearly amortized cost of the option purchased at beginning of the index term.  Intrinsic Value or Pro-rata Method: the equity adjustment is equal to the index- based interest credited amount based on the current index values. |

<!-- image -->

## AG 54

## Nonforfeiture Requirements for Index-Linked Variable Annuity Products

<!-- image -->

<!-- image -->

Applies to new issues starting July 2024

Defines the Interim Value as a Fixed Income Proxy + Market Value of Options (MVO)

Key Benefits:

-  Keeps the Interim Value equal to the premium at issue
-  Avoids forecast profitability issues related to caps on the market value of options in the Interim Value
-  Gives the full market value of options to the policyholder

## Capital Requirements

RILA utilizes VA PBR framework while FIA utilizes a factor-based RBC paradigm

## RILA

-  Principle-based
-  Consistent statutory reserve and C3 framework
- →Calculate C3 based on the difference between the CTE 98 and the statutory reserve, where both are on the same distribution of scenarios

<!-- image -->

FIA

-  Factor-based
- →C3 Phase 1 does not apply to FIA, although the insurer risks inherent in FIAs are like those in traditional FDAs
-  Redundancy in statutory reserve and capital
- →Companies with profitable well-matched business may be required to hold twice as much capital on simple FIAs as on otherwise comparable FDAs
-  VM-22 may alleviate the capital burden, however, the adoption date is still at least two years away

## Expected Changes for FIA Statutory Capital

Generally uncertain: Capital changes may not be finalized until after 1/1/2026

|                         | Existing Framework                         | Proposed Framework (VM-22)                                                                                                                                                                                                                |
|-------------------------|--------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Overall approach        | Measured using a factor-based RBC paradigm | Currently unclear Pushing for a similar approach to VAs under VM-21 / C3 Phase II → Capital is calculated using the PBR reserve distribution but with a higher CTE metric                                                                 |
| Applicability           | All policies, as applicable                | Currently unclear Potentially prospective only (with pre-PBR business still under the existing framework) but may eventually transition to all business                                                                                   |
| Calculation granularity | Grouped for all business in scope          | Currently unclear Some industry sentiment for  Aggregating results at the highest possible level within non- VA (prior to deriving CTE metrics)  Aggregating both non-VA (VM-22) and VA (VM-21) results (prior to deriving CTE metrics) |
| Economic Scenarios      | N/A                                        | Stochastic real-world scenarios - GOES currently under development (to be used for all PBR)                                                                                                                                               |

<!-- image -->

## Offshore Reinsurance

As a strategy to manage annuity business

- " The rapid increase in reinsurance activity over the past two years has, with increasing frequency, involved the use of offshore reinsurance entities, both affiliated and unaffiliated. Such reinsurance activity has focused on annuity and other asset-intensive lines of business 1 "

## PRO

-  Economic reserving and capital regime could reduce capital strain and facilitate economic-based ALM/hedging strategies
-  Bermuda's 'covered agreement' status with the US means that (re)insurers licensed and domiciled in Bermuda will not be required to post reinsurance collateral
-  Lower investment risk factors and higher investment flexibility

## CON

-  Increased capital requirements after Consultation Paper (CP) became effective
-  Potential data limitation and counterparty risk when dealing with third-party reinsurers

[1 Asset-Intensive Reinsurance Ceded Offshore From U.S. Life Insurers (With Focus on Bermuda); American Academy of Actuaries; February 2024](https://www.actuary.org/sites/default/files/2024-02/risk-brief-bermuda-reinsurance_0.pdf)

<!-- image -->

## AGENDA

- 01 Interim value, AG 54, and IIC RILA standards
- 02 PBR new scenarios (GOES)

03 RILA risks

- 04 RILA hedging
- 05 RILA renewal rates
- 06 FIA interest rate lapse experience
- 07 RILA reinsurance

## RILA: HOW DOES INTERIM VALUE FUNCTIONALLY WORK?

## Choice 2 details

Choice A: Fixed income proxy in interim value

Choice B: MVA tied to SCP (similar to FA / FIA)

<!-- image -->

## Choice 2 details

1. Option value commonly based on a closed form or risk-neutral scenarios
2. Transaction costs related to selling the options not ATM; approaches vary in the industry (prospectuses don't detail)
3. Unamortized option cost is subtracted because a 6-year index account could be "credited" the option value from a 6-year period with a surrender in year 1

Majority apply Black-Scholes for the derivative component with a mix of product design including /excluding the MVA component

## AG 54 NONFORFEITURE REQUIREMENTS 01

| Section                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Commentary                                               |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| Background the conditions for variable annuities that are currently exempt from the NAIC Model 805 nonforfeiture requirements offering products that do not provide separate account returns should comply with SNFL                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | • Outlines - Companies                                   |
| Scope annuity exempt from NAIC Model 805 on the basis that it is a variable annuity (provides daily values based on market value of separate account includes index-linked crediting features                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | • Any index-linked assets) and                           |
| Key dates 7/1/2024 Effective 2/24/2023 Adopted by LIAC                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 12/11/2022 Adopted by LATF  <!-- image -->               |
| Principles defined in the contract provide equity between policyholders and insurers are consistent with value of the Hypothetical Portfolio over the Index Strategy Term is equal to the Hypothetical Portfolio                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | • Interim Values • Interim Values The Interim Value      |
| • Hypothetical Portfolio = Derivative Asset Proxy + Fixed Income Asset Proxy - Fixed Income Asset Proxy: Can be defined on a book value or market value basis - Derivative Asset Proxy: Assumptions used to determine market value (e.g., implied volatility, risk-free rates, dividend yields) must be consistent with observable market value inputs and parameters where possible • Interim Values must be materially consistent with value of a Hypothetical Portfolio less a provision for trading costs - Interim Values should be consistent with the market value of hypothetical assets supporting the contract - The market value of those assets may be determined by a fair value methodology or by applying an MVA to the book value • If the contract provides Interim Values determined using an alternative methodology, the company must demonstrate consistency with a Hypothetical Portfolio methodology: - For each combination of Index Strategy and Index Strategy Term - Under a reasonable number of realistic economic scenarios | Conditions for exemption from nonforfeiture requirements |

## AG 54 does not strictly require the use of an MVA or market value-based Fixed Income Asset Proxy

## INTERSTATE INSURANCE COMPACT: RILA PRODUCT DESIGN STANDARDS 01

| Section                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Commentary             |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| • Establishes standards for RILA to ensure reasonable uniformity under the Interstate Insurance Product Regulation Compact ("IIPRC"), as enacted into law by each of the 45 IIPRC member states 2 (plus Washington D.C. and Puerto Rico)                                                                                                                                                                                                                                         | Background             |
| Scope deferred index-linked annuity contracts exempt from the NAIC Model 805 (Standard nonforfeiture law)                                                                                                                                                                                                                                                                                                                                                                        | • Individual           |
| Key dates 4/25/2024 8/12/2024 Adopted Effective                                                                                                                                                                                                                                                                                                                                                                                                                                  |                        |
| • A Market Value Adjustment ("MVA") is not required as a part of the Interim Value calculation - It may be applied to Interim Value if book value basis is used for the Fixed Income Asset Proxy 1 - It may be included in net investment return if Hypothetical Portfolio value is determined using market value of Fixed Income Asset Proxy - The MVA must be applied equally during periods that would result in both increases and decreases to the Fixed Income Asset Proxy | Actuarial requirements |
| Actuarial Guideline 54 • AG 54 allows state approval of interim value methods that are "materially consistent" with the Hypothetical Portfolio - Under the Interstate Insurance Contract, Interim Values must be determined using a Hypothetical Portfolio methodology                                                                                                                                                                                                           |                        |

The IIPRC actuarial requirements do not restrict RILA product design with regards to market value adjustments

1. An MVA applied to the Interim Value (or Strategy Value) must comply with the "Additional Standards for Market Value Adjustment Feature Provided Through a Separate Account"

2. States not included: NY, CA, FL, SD, SC

© Oliver Wyman

## GENERATOR OF ECONOMIC SCENARIOS ("GOES"): SUMMARY 02

|                              | Valuation Manual GOES Adoption                                                                                                                                                                                                                                                                                                                                                                           |
|------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 Effective date             | • 1/1/2026 (current target)                                                                                                                                                                                                                                                                                                                                                                              |
| 2 Scope and application      | • Prescribed ESG for reserves and capital calculations • Provided by third party vendor (Conning) • Likely to require licensing of the generator for dynamic scenario generation and expanded                                                                                                                                                                                                            |
| 3 Notable facts              | • Negative interest rates allowed for maturities less than 20 years • Mean reversion target for the 1Y and 20Y Treasury diverges from AIRG methodology, leads to higher long-term averages than AIRG for yield curves generated as of 12/31/2023 • Equity returns are lower than AIRG for tail scenarios • Equity-treasury linkage, increasing the correlation between equity returns and treasury rates |
| 4 Field test  <!-- image --> | • Second field test is underway • Scenario sets and additional information available on NAIC website: https://naic.conning.com/scenariofiles                                                                                                                                                                                                                                                             |

22

## GOES: 1-YR TREASURY - 10,000 SCENARIOS: GOES VS. AIRG

Average annual return for first 15 projection years

<!-- image -->

GOES produces highly dispersed short-term Treasury maturity scenarios. The average interest rate through 15 years is elevated

## GOES: 10-YR TREASURY - 10,000 SCENARIOS: GOES VS. AIRG

Average annual return for first 15 projection years

<!-- image -->

While centered around the same average, the GOES scenario set has a much wider dispersion of rates

## GOES: NEGATIVE RATE SCENARIO ANALYSIS 02

## Minimum rate over the 360 month projection period

| 1M    | 3M    | 6M    | 1Y    | 2Y    | 3Y    | 5Y    | 7Y    | 10Y   | 20Y   | 30Y   |
|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| -1.1% | -1.1% | -1.0% | -0.9% | -0.8% | -0.7% | -0.5% | -0.3% | -0.1% | 0.2%  | 0.4%  |

<!-- image -->

Flooring successfully keeps rates above the guidance minimum of -1.0% for the 1Y Treasury and 0% for the 20Y Treasury . More than 5% of short-term tenors remain negative after rates have stabilized 30 years into the projection

## RILA: RISKS AND MITIGANTS 03

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

| Risks                                                  | Risk level                                                                                        | Description                                                                                                                        | Mitigants         |
|--------------------------------------------------------|---------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| Collateral calls on put options                        | Risk of down markets creating a collateral call                                                   | Ensure adequate liquidity or, cross hedge with other annuity products (VA GMxB)                                                    | 1  <!-- image --> |
| Spread compression (due to immediate drop in equities) | Poor equity performance in early years will result in lower "spread $" in later years             | Limited ability to mitigate                                                                                                        | 2  <!-- image --> |
| Basis / timing of derivatives purchase                 | Many companies "strike" policies daily, but purchase derivatives 2-4 times a month                | Purchase hedges more frequently or ensure policies are issued on the frequency you hedge                                           | 3  <!-- image --> |
| Lapse                                                  | Assuming low "shock" lapses and relying on profits after the surrender charge period              | Price assuming adequate shock lapses (representative of the industry or similar products)                                          | 4  <!-- image --> |
| Balance sheet mismatch                                 | Differences in the MtM value of assets relative to the interim value                              | Ensure MVA reference rates align with fixed income Request BV treatment of assets or MVA in reserves                               | 5                 |
| Transaction costs for exiting derivative positions     | Costs to exit derivatives due to decrements can be costly, in particular for longer dated options | Ensure there is flexibility in the assumption used in exiting derivatives to allowance variance in cost of exiting hedge positions | 6  <!-- image --> |

<!-- image -->

- [ ] High Medium

<!-- image -->

<!-- image -->

- [ ] Low

Majority of risks can be mitigated through product design, hedging, pricing assumptions or liquidity management

<!-- image -->

## Circumstances under which ALM risks deviate from FIA

1

2

## Capital: Asset sales when account loses value

- When the index losses exceed the buffer amount, account value losses trigger a sale of assets associated with deep OTM puts
- If market value of bonds is lower than book value, the insurer experiences a loss
- Possible to reduce this risk by aligning interest rate / credit spread duration with term of indexed crediting (severely reduces upside). If exposure remains, need to quantify potential cost/risk

## Liquidity: Collateral on derivatives

- Insurer may need to post additional collateral on options in adverse markets (e.g., on the short put)
- Collateral posting is a liquidity issue; important to document and charge for the potential liquidity need, but not immediately a source of concern for the B/S (unless potential future losses are captured in advance of term maturity by VM-21 reserves)

Bond market value

## Illustration of capital risk

Above BV

Below BV

<!-- image -->

RILA liquidity should be considered in pricing and asset allocation

## Commentary:

- Carriers with a small inforce portfolio: often ignore collateral management in pricing due to low materiality in the overall balance sheet
- Carriers with large VA GMxB portfolios: receive collateral when equities decrease which offsets RILA liquidity needs
- RILA liquidity should be considered in pricing and asset allocation

03

## RILA: SIGNIFICANT EARLY EQUITY DROP

Illustrative scenario demonstrating severe collateral call on RILA portfolio with equity and credit spread shock

| Scenario                                                                                                        | Description   | IRR   | ROA             |
|-----------------------------------------------------------------------------------------------------------------|---------------|-------|-----------------|
| Baseline RILA earnings projection, assuming a 6% equity growth each year with level credit spreads              | 22%           | 1.10% | Baseline        |
| • Year 1 equity growth: 6% • Year 2 equity growth: -40%, credit spreads increase 3% • Year 3+ equity growth: 6% | 3%            | 0.02% | Liquidity shock |

## Commentary

- Large equity shock results in 30% of assets liquidated for derivative collateral
- Assets at a significant mark-to-market loss due to credit spread increase; sales result in losses
- Liquidity risk can be mitigated through the use of FHLB borrowing or more liquid asset allocations

<!-- image -->

Collateral calls are a significant risk on RILA portfolios; as inforce AUM grows, carriers must prepare for large collateral needs

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## ANALYSIS OF RENEWAL RATE STRATEGIES: SUMMARY 1-year S&amp;P accounts with 10% buffer and cap issued 2018 - 2022 05

| Company     | Option cost change (initial to most recent renewal) - Maximum   | Option cost change (initial to most recent renewal) - Average   | Option cost change (initial to most recent renewal) - Minimum   | Commentary                                                                                              |
|-------------|-----------------------------------------------------------------|-----------------------------------------------------------------|-----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| Allianz     | 3.2%                                                            | 1.3%                                                            | -0.2%                                                           | Increases driven primarily by 2020/2021 vintage                                                         |
| Brighthouse | 1.6%                                                            | 1.0%                                                            | 0.5%                                                            | Limited renewal data available                                                                          |
| Symetra     | 2.1%                                                            | 1.4%                                                            | 0.4%                                                            | Increases driven primarily by 2020/2021 vintage                                                         |
| Prudential  | 3.3%                                                            | 1.9%                                                            | 0.1%                                                            | Limited renewal data available (appear to be limiting the cap decreases for recent issues in 2020/2021) |
| Jackson     | 1.8%                                                            | 0.7%                                                            | 0.1%                                                            | Relatively flat option budget and appears they are limiting the decrease in caps for renewal            |
| Lincoln     | 5.3%                                                            | 4.0%                                                            | 2.0%                                                            | Less comparable due to difference in strategy                                                           |
| Equitable   | 5.0%                                                            | 3.5%                                                            | 1.6%                                                            | Less comparable due to difference in strategy                                                           |

## Renewal rate strategy

Issue date basis

Renewal = new money

Most common and recommended approach

Key RILA sellers generally keep option budgets constant, but have increased them in the past to support policyholder experience

## ANALYSIS OF RENEWAL RATE STRATEGIES: BRIGHTHOUSE 1 year 10% buffer S&amp;P 500 with cap 05

<!-- image -->

Recently issued policies have seen large cap decreases to stabilize renewal option costs

## ANALYSIS OF RENEWAL RATE STRATEGIES: LINCOLN

1 year 10% buffer S&amp;P 500 with cap

<!-- image -->

Strategy of setting renewal caps equal to new money caps causes large changes in option cost when interest rates change

## FIA LAPSE RATES BY MARKET RATE 1 MINUS CREDITED RATE

Accumulation product (non-GLWB); bubble size based on lapse count

## In surrender charge period

Lapse rate

<!-- image -->

-2% -1% 0% 1% 2% 3% 4% 5% 6%

## Shock

Lapse rate

<!-- image -->

-2% -1% 0% 1% 2% 3% 4% 5% 6% Market rate 1 - credited rate Ultimate Lapse rate

## Legend:

<!-- image -->

<!-- image -->

<!-- image -->

2013 - 2021 experience

2022 experience

2023 experience

Experience trend line

<!-- image -->

-2% -1% 0% 1% 2% 3% 4% 5% 6% Market rate 1 - credited rate

Experience from 2013-2021 does not predict 2022 and 2023 lapses Participants are interested in reinsuring RILA, but significant barriers exist to implementing a transaction

<!-- image -->

<!-- image -->

| Barrier                                     | Barrier                                                                                                                        |   Details |
|---------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|-----------|
| Volatility in AUM                           | RILA allows for downside i.e., fixed income would need to be sold                                                              |         1 |
| Limited offset with VA GMxB with reinsurers | Most reinsurers do not have the ability to lower TAR for RILA products, whereas most cedants can combine with VA GMxB          |         2 |
| Block size                                  | Most blocks are relatively small and not a major portion of their balance sheet                                                |         3 |
| Hedge complexity and collateral management  | Hedging is usually done by the ceding company and collateral would need to be managed / be available under down equity markets |         4 |

## KEY TAKEAWAYS

- 01 AG 54 has little impact on market product designs, and the IIC RILA standard should make filing more convenient
- 02 GOES scenarios provide a wider range of results than the existing scenario generator
- 03 Collateral management is a key risk for RILA products
- 04 FIA lapse experience through 2023 helps to inform interest rate dynamic lapse functions going forward

## Questions?

<!-- image -->

<!-- image -->

## Focus of Future Session

Audience Survey

- 1) Interplay between hedging / reserving / capital
- 2) Risks and operational considerations around hedging programs
- 3) Modelling of PH behaviour
- 4) Managing programs when FIA/RILA/VAs (or some combinations thereof) offered simultaneously
- 5) Reinsurance strategies
- 6) Next wave of products with looming and prolonged rate cuts

<!-- image -->

## Presenter Bio

Grace Chang, FSA, MAAA

<!-- image -->

Consulting Actuary

[grace.chang@milliman.com](mailto:grace.chang@milliman.com)

Grace is a Consulting Actuary at Milliman. Since joining the firm, she has primarily worked on financial reporting and modeling for annuity products. She was supporting annuity financial reporting for a large U.S. insurer for almost 5 years. The position involved implementing the production process for a new reporting framework and providing analysis on quarterly financials to senior management.

Her most recent project involved assisting a Bermuda reinsurer to set up Flow operations. In that role, she helped develop the operating cadence, including governance around various processes, for reporting, valuation, and pricing.

During her time with Milliman, Grace has worked on a variety of projects including pricing, with a focus on fixed and structured annuities, risk policy development/model validation, and valuation system conversion. She is also experienced with M&amp;A deals and worked on several reinsurance transactions for various clients.

<!-- image -->

<!-- image -->

Nicholas Carbo, FSA, MAAA

Senior Principal

[nicholas.carbo@oliverwyman.com](mailto:nicholas.carbo@oliverwyman.com)

Nicholas Carbo is a Senior Principal with the Actuarial Practice of Oliver Wyman. He has close to 20 years of experience working in the life and annuity industry. His areas of focus are fixed annuities (FA), fixed index annuities (FIA) experience studies / assumptions, product development, and merger and acquisitions (M&amp;A).

Nick leads Oliver Wyman's FA and FIA annual experience studies. He also leads the product development and strategy initiative at the firm.

Nick joined Oliver Wyman in 2017. Prior to joining, he was leading Annuity Product Management and Pricing at MassMutual. He also held several roles at various companies in different areas including hedging, experience studies, product monitoring, financial modeling, and administration configuration.

## Please remember to complete the webcast evaluation:

<!-- image -->

<!-- image -->

<!-- image -->

## 2024 Health Meeting

June 23-26, 2024 | Baltimore, MD July 23-25, 2024 | Virtual Event

## 2024 Valuation Actuary Meeting

August 25-28, 2024 | New York, NY September 17-19, 2024 | Virtual Event

<!-- image -->

<!-- image -->

## 2024 Underwriting Innovations Symposium

July 14-16, 2024 | Rosemont, IL

## 2024 ImpACT Conference

October 27-30, 2024 | National Harbor, MD November 13-14, 2024 | Virtual Event

View the full calendar:

<!-- image -->