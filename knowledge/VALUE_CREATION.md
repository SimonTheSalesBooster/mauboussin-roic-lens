# Michael J. Mauboussin on Value Creation: the full model map

Research brief for a compounding portfolio built on ROIC and ROIIC. Everything below is paraphrased from primary sources (Mauboussin and Dan Callahan, Counterpoint Global / Morgan Stanley Investment Management; earlier Credit Suisse papers; *Expectations Investing* with Alfred Rappaport). Short quotes are kept under 20 words. Every section ends with its sources. Figures are as the papers report them; dates matter because many tables get refreshed between editions.

Compiled 2026-10-05. Primary PDFs were read in full text (via Internet Archive copies of the morganstanley.com PDFs, because the live site blocks automated downloads).

---

## 0. The whole map on one page

Mauboussin's value-creation thinking is one chain. Each link has its own paper.

```
Price  =  steady-state value  +  present value of growth opportunities (PVGO)
                (NOPAT / k)          = f( how much you invest,
                                           at what spread (ROIIC - k),
                                           for how long (CAP / fade) )
```

1. **The one dollar test.** A company creates value only when a dollar it invests becomes worth more than a dollar in the market. That happens when return on invested capital (ROIC) exceeds the cost of capital (WACC). Growth at ROIC = WACC is a treadmill: faster or slower, you go nowhere.
2. **Measure ROIC properly** (NOPAT / invested capital), then fix it for intangibles, excess cash, goodwill, leases and write-offs. The answer depends on the question you ask: Microsoft fiscal 2022 ROIC ranges from 34% to 94% depending on the method.
3. **Look at the margin, not the average.** ROIIC (change in NOPAT / lagged change in invested capital) tells you whether new money earns more or less than old money. Use 3- or 5-year rolling windows. Never compare ROIIC directly to WACC; for a true economic return use MEROI.
4. **Growth = reinvestment rate x ROIIC.** Growth only adds value when ROIIC > WACC. The higher the spread, the more sensitive value is to growth.
5. **How long** the spread lasts (competitive advantage period, CAP, or its inverse, the fade rate) is the "neglected value driver" (2026 paper). Sector fade rates run 0.10 to 0.30 per year.
6. **Base rates discipline the forecast**: sales growth regresses hard; ROIC regresses but persists more in some sectors; large companies grow slowly; about half of listed companies are gone within 10 years.
7. **The moat explains the spread and its duration**: industry map, five forces, barriers, the value stick (willingness to pay vs willingness to sell), value chain, and a 70-question checklist.
8. **Capital allocation turns the spread into per-share value**: M&A (premium vs synergies, SVAR), buybacks (golden rule), dividends, intangible investment, working capital. Five principles plus a checklist.
9. **Expectations investing ties it to price**: reverse-engineer what the price implies (price-implied expectations, PIE), find the value trigger with the biggest effect (the "turbo trigger"), and buy or sell only with a margin of safety between price and expected value.

---

## 1. The foundational identity: steady state plus growth opportunities

**Model (Miller and Modigliani 1961, used throughout Mauboussin's work).** Corporate value splits into two parts:

- **Steady-state value** = current normalized NOPAT / cost of capital (+ excess cash). This assumes today's earnings persist and new investment earns exactly the cost of capital (so it neither adds nor destroys value).
- **Future value creation (PVGO)** = what the market pays for investments expected to earn more than the cost of capital.

Formula as given in "What Does a Price-Earnings Multiple Mean?" (2014):

```
Value of firm      = steady-state value + future value creation
Steady-state value = NOPAT / cost of capital  (+ excess cash)
Future value creation = Investment x (ROIC - k) x CAP
                        ---------------------------------
                               k x (1 + k)
Equity value = steady state + future value creation + excess cash - debt
```

Key implications:
- If incremental return equals the cost of capital, the second term collapses to zero. Growth then adds nothing.
- **Commodity (steady-state) P/E = 1 / cost of equity.** At 8% cost of equity it is 12.5x. Paying more than that means paying for expected value creation.
- Over 1961 to 2013 the steady state explained roughly two-thirds of the S&P 500's value and expected value creation about one-third. The 2024 moat paper extends this through mid-2024 with the same average split; the share of value from expected creation was near zero or negative in 1974 and 2011 and very high around 1999.
- The commodity P/E was 5.1x in 1981 (peak rates) and 16.7x in June 2020; average about 10.7x since 1961. The actual S&P 500 P/E has averaged about 35% above the commodity multiple.
- Bruce Greenwald's "everything is a toaster" point: as competition drives incremental returns to the cost of capital, the warranted P/E glides toward the commodity multiple. Example in the 2014 paper: a company starting at 56% ROIC and 25% growth (about 70x P/E) fading to 8% ROIC and 5% growth over 25 years ends at 12.5x.
- **Decline-adjusted steady state** (Gordon form with negative growth): NOPAT x (1 + g) / (k - g). With NOPAT $100, k 10%, g -10%, value is $450, a 4.5x multiple. Low multiples can be justified even for good companies if the current earnings base is shrinking.

Sources:
- Mauboussin and Callahan, "What Does a Price-Earnings Multiple Mean? An Analytical Bridge between P/Es and Solid Economics," Credit Suisse, 29 Jan 2014. https://strawman.com/member/uploads/objects/a9/41159492407c5bf57c2e67861056bed2decf7d.pdf
- "The Math of Value and Growth: Growth, Return on Capital, and the Discount Rate," Consilient Observer, 9 Jun 2020. https://www.morganstanley.com/im/publication/insights/articles/article_themathofvalueandgrowth.pdf
- "Measuring the Moat," Consilient Observer, 15 Oct 2024 (exhibit 2 update). https://www.morganstanley.com/im/en-us/institutional-investor/insights/consilient-observer/measuring-the-moat.html

---

## 2. How to calculate ROIC (and why the answer depends on the question)

Primary paper: "Return on Invested Capital: How to Calculate ROIC and Handle Common Issues," 6 Oct 2022 (republished with 2025 copyright).

### 2.1 Definitions

```
ROIC  = NOPAT / Invested capital   (use average invested capital)
NOPAT = EBITA - cash taxes
      ~ EBITA x (1 - cash tax rate)          (good shortcut)
EBITA = EBIT + amortization of ACQUIRED intangibles
            + embedded interest in operating lease expense (US GAAP)
Cash taxes = tax provision (adjusted for unusual items)
           - increase in net operating deferred tax liabilities
           + tax shield on interest (net interest x marginal rate)
```

Why add back amortization of acquired intangibles but not depreciation: the company already expenses the spending that maintains and grows those intangibles, so amortizing the purchased stock as well would penalize it twice. Depreciation of physical assets is a real operating cost (wear and tear).

Cash taxes run a bit below reported taxes for growing firms (Damodaran estimate: about 95% of reported in 2021). Note: US TCJA requires R&D to be amortized over 5 years for tax from 2022 and caps interest deductibility at 30% of EBIT (affects about a quarter of profitable Russell 3000 firms).

**Invested capital, two equivalent routes (double-entry bookkeeping):**

| Operating approach (preferred) | Financing approach |
|---|---|
| Current assets (minus excess cash) | Short-term debt |
| minus non-interest-bearing current liabilities = net working capital | + long-term debt (+ lease obligations) |
| + net PP&E (incl. capitalized internal-use software) | + deferred taxes, other "equity equivalents" (underfunded pensions, unearned revenue) |
| + operating lease right-of-use assets | + preferred stock |
| + acquired intangibles + goodwill | + common equity |
| + other operating assets | |

Prefer the operating side: it shows what assets are actually deployed and exposes excess cash. Financing-side shortcuts hide cash bloat. Nonoperating items (excess cash, equity stakes, unconsolidated subsidiaries, overfunded pensions, tax loss carryforwards) are left out of invested capital but added in valuation.

Necessary cash rule of thumb: about 2% of revenue for steady-state companies, up to 5% for less predictable, faster-growing ones. Example: including all of Microsoft's $105bn of cash would cut fiscal 2022 ROIC from 49% to 29%.

Negative net working capital (negative cash conversion cycle) means suppliers finance the business. US net working capital fell from nearly 30% of assets in the 1970s to under 10% today.

### 2.2 Links to free cash flow, economic profit and growth

```
FCF              = NOPAT - investment (= change in invested capital)
Economic profit  = (ROIC - WACC) x invested capital
                 = NOPAT - (invested capital x WACC)
Max self-funded growth = ROIC x (1 - payout ratio)
                       = ROIC x reinvestment rate
```

- A DCF on FCF and an economic-profit model give identical values if inputs agree (appendix shows $5,000 both ways with 8% NOPAT growth, 14.4% ROIIC, 7% WACC). Starting invested capital does not affect value; only future cash flows do.
- Use your DCF's implied ROIC path as a sanity check (base NOPAT $100, IC $500, 10% NOPAT growth, $25/yr investment gives year-2 ROIC 22%; ask if that trajectory fits the competitive outlook).
- Companies growing faster than ROIC need external capital. Walmart grew at roughly twice its ROIC for its first ~15 public years and still created huge value because ROIC was far above its cost of capital.
- Companies growing slower than ROIC can pay out cash without hurting growth (ROIC 20%, growth 10%: invest $50, pay out $50 of $100).
- Colloquial FCF (cash from operations minus capex) is not fit for valuation: it adds back stock-based compensation, includes financing costs, and misses capex done through finance leases (Amazon 2019: true capex about 75% above the reported line once lease principal is included).

### 2.3 Practical adjustments (judgment calls)

- **Restructuring:** strip out the accounting charges but keep any extra capex; credit credible cost savings in future NOPAT.
- **Write-offs / impairments:** add back goodwill and intangible impairments to invested capital (hold management accountable for past deals). For serial asset write-offs add them back too. Maintenance capex well above depreciation predicts future write-offs.
- **Litigation:** affects shareholder value through liabilities more than ROIC.
- **Minority interests:** compute ROIC as normal; adjust shareholder value.
- **Buybacks:** with excess cash stripped out, buybacks have no effect on ROIC (unlike ROE). Enterprise value / invested capital is unchanged too.

### 2.4 Empirical picture (Russell 3000 ex financials and real estate)

- Mode of the ROIC distribution in 2021: 5% to 10%. Nearly 30% of companies sit at the extremes (<= -20% or >= 30%).
- Aggregate ROIC rose from 7.6% (1990) to 11.4% (2021). Sales-weighted ROIC is above aggregate: big firms earn more.
- Top quintile median ROIC rose and bottom quintile fell 1990 to 2021; middle three stable. Intangibles explain much of both tails.
- Economic profit is very concentrated: 2017-2021 top decile created about $675bn/yr, bottom decile destroyed about $220bn, the middle 80% added only about $70bn. Apple, Microsoft and Alphabet produced about one-fifth of the total.
- Market recognizes ROIC: correlation between (ROIC - WACC) and EV / invested capital was 0.59 for the top 500 companies in 2021 (0.58 in 2022, rising to 0.78 when expected sales growth is added).

### 2.5 ROIIC: return on incremental invested capital

```
ROIIC(1-yr)  = (NOPAT_yr1 - NOPAT_yr0) / (IC_yr0 - IC_yr-1)
ROIIC(3-yr)  = (NOPAT_yr3 - NOPAT_yr0) / (IC_yr2 - IC_yr-1)
```

Example: IC goes $10,000 to $11,000, NOPAT $2,000 to $2,300, ROIIC 30%.

Caveats Mauboussin stresses:
- One-year figures are noisy (lumpy capex, M&A: the Activision deal lifted Microsoft's invested capital about 30% traditional, 20%+ adjusted). Use 3- or 5-year rolling.
- ROIIC assumes returns on existing capital are unchanged, often unrealistic.
- High ROIIC can come from capital efficiency or from operating leverage (change in operating profit / change in sales), which is usually transitory. Investors are poor at anticipating operating leverage, which is why historical ROIIC can hint at earnings moves not yet priced.
- **ROIIC is not a true economic return.** It overstates returns when above the cost of capital and understates them when below, more so the longer the CAP. Do not compare it directly to WACC. Use MEROI (section 5) for that.

### 2.6 Decomposition for strategy

```
ROIC = NOPAT margin (NOPAT/Sales) x invested capital turnover (Sales/IC)
```

- High margin, low turnover points to differentiation (study the source of willingness to pay). Low margin, high turnover points to cost leadership (study cost drivers). Example: a 3% margin x 6.0 turns and an 18% margin x 1.0 turn both give 18% ROIC.
- Rare firms have both; usually reinforced by scale economies.
- In the 2026 CAP paper, companies in the top ROIC quintile for ten straight years (2,790 occurrences, 1970-2024) were above average on both, but margin mattered far more: their median NOPAT margin was 2.8x the universe median vs 1.4x for turnover. Sustained high ROIC is mostly a differentiation story.
- DuPont-style tree for further breakdown: gross margin, EBITA margin, cash tax rate, working capital, fixed capital and intangible/other contributions to turnover. Compare each to peers.

### 2.7 Divisions

Marakon estimated that for many companies all value creation sits in about 50% of invested capital. Build segment ROICs that must sum to the company total; use comparables; test with management. Activists are good at this.

### 2.8 Limitations

- **Financials:** use ROE (adjusted net income / book equity) and FCFE at the cost of equity.
- **M&A:** ROIC is the wrong tool (cost hits invested capital at once, benefits arrive over time). Use NPV: PV of synergies vs premium. Firms with high ROIC tend to do better deals.
- **Which ROIC?** Microsoft fiscal 2022:

| Method | Result | Question it answers |
|---|---|---|
| Exclude acquired goodwill and intangibles, no intangible adjustment | 94% | Underlying (organic) ROIC |
| Include goodwill/intangibles, no adjustment | 49% | ROIC as reported |
| Exclude goodwill/intangibles, capitalize internal intangibles | 48% | Organic ROIC after intangible investment |
| Include goodwill/intangibles, capitalize internal intangibles | 34% | Full economic ROIC |

Lesson: pick one definition firm-wide so comparisons are valid, and say which question you are answering.

Sources:
- Mauboussin and Callahan, "Return on Invested Capital: How to Calculate ROIC and Handle Common Issues," Consilient Observer, 6 Oct 2022. Page: https://www.morganstanley.com/im/en-us/institutional-investor/insights/consilient-observer/return-on-invested-capital.html ; PDF: https://www.morganstanley.com/im/publication/insights/articles/article_returnoninvestedcapital.pdf
- Older version: "Calculating Return on Invested Capital: How to Determine ROIC and Address Common Issues," Credit Suisse, 4 Jun 2014. https://www.shareholderforum.com/returns/Library/20140604_Mauboussin-Callahan.pdf (download failed; cited from search metadata)
- "ROIC and the Investment Process: ROICs, How They Change, and Shareholder Returns," 6 Jun 2023. https://www.morganstanley.com/im/publication/insights/articles/article_roicandtheinvestmentprocess.pdf

---

## 3. Intangibles: how they distort ROIC and how to fix them

Papers: "One Job" (2020), "Market-Expected Return on Investment" (2021), "Intangibles and Earnings" (2022), "ROIC and Intangible Assets" (2022), ROIC paper (2022).

### 3.1 The problem

- Since FASB's 1974 decision, R&D (then advertising, training, software development) is expensed, while tangible investment is capitalized and depreciated. Only acquired intangibles hit the balance sheet.
- Result: intangible-heavy firms show low NOPAT and low invested capital ("asset light"); tangible-heavy firms show the opposite. Earnings mix profit with investment.
- Scale: intangibles now contribute roughly twice as much to firm value as tangibles. In the US, tangible investment was 1.7x intangible in 1979; by 2017 intangible was 1.4x tangible. For the Russell 3000 (2019): R&D about $435bn, capex about $930bn, investment-type SG&A above $1.5tn. Intangible investment (about $1.8tn) was more than double capex (about $0.8tn) in 2020.
- Nearly 40% of US listed companies lost money in 2019-2020 vs under 20% in the 1970s; part of that is expensed investment, part genuinely unprofitable businesses. Separating the two is the job.
- Earnings relevance (Baruch Lev) has fallen steadily for intangible-heavy companies; the value factor weakened partly because book value is understated. Reclassifying intangibles moved 40-60% of stocks between "value" and "glamour" buckets (Lev and Srivastava).

### 3.2 The fix: capitalize and amortize

Procedure:
1. Decide what share of each SG&A component is investment (vs maintenance).
2. Pick a useful life for each.
3. Remove the investment portion from operating expense, add amortization of past investment. NOPAT rises (for a growing firm) by investment minus amortization.
4. Add the same net amount to investment; build "capitalized intangibles, net" on the balance sheet (perpetual inventory method if history is short; go back at least as far as the longest life).
5. FCF is unchanged. Only the split between profit and investment changes, so you can see magnitude of investment and return on it.

**Parameter sets Mauboussin uses:**

| Source | Investment share | Useful life |
|---|---|---|
| Hulten (Microsoft-specific) | R&D 100%, Sales and marketing 70%, G&A 20% | R&D 6 yrs, S&M 2 yrs, G&A 2 yrs (Corrado and Hulten) |
| Generic academic default | 100% of R&D, 30% of non-R&D SG&A | standard life |
| Iqbal, Rajgopal, Srivastava, Zhao (42 industries) | Main SG&A 0-80% (avg 54%); R&D 7-98% (avg 76%) | Main SG&A 0.25-5 yrs (avg 3.3); R&D 0.5-7 yrs |
| Enache and Srivastava | Main SG&A split into maintenance (matched to sales) vs investment; investment share rose from ~40% (mid-1980s) to ~60% recently | |

Industry extremes (Iqbal et al.): pharma about 68% of Main SG&A and 89% of R&D are investment (4.2-4.5 yr lives); business supplies only 11% of Main SG&A. Capitalizing 75% of SG&A over 4 yrs moved a pharma company's operating margin from -0.9% to 14.6%; a business-supplies company moved only from 3.4% to 4.0%. For the S&P 500 (60% capitalized, 4-year life, 6% growth) operating margin rises from 15.2% to 16.7% and net income about 12% (about $170bn).

Caution: some R&D at mature digital firms is maintenance, so 100% capitalization of R&D can be too generous. R&D returns appear lower than in the 1980s-early 1990s.

### 3.3 What the adjustment does to ROIC

- Microsoft fiscal 2022: intangible investment $41bn, amortization $31bn, NOPAT $70bn to $80bn (+14%); invested capital $165bn to $260bn (+58%); ROIC 49% to 34%. Intuition: you blend a 49% high-return core with an 11% "new layer" (10/90) to get 34%.
- Snowflake fiscal 2022: NOPAT -$704m to about +$52m; invested capital $230m to nearly $2.1bn; ROIC goes from deeply negative to slightly positive.
- Universe effect (Russell 3000, 2021): median ROIC barely moves (8.84% traditional vs 8.96% adjusted), but the tails shrink (lowest bin 8% to 4% of firms; highest bin 11% to 8%). High ROICs fall, low ROICs rise.
- Aggregate 1990-2022: traditional 9.5% vs adjusted 9.2%.
- Markups that look like rising market power mostly flatten once intangibles are treated as cost.

### 3.4 Characteristics of intangible assets (why they matter for moats)

Non-rival (usable by many at once) and only partially excludable (Romer). Haskel and Westlake's four S's:
- **Scalability:** high fixed cost, near-zero marginal cost; with network effects gives "winner-take-most" (Arthur's law: high-tech markets often 70-80% one player).
- **Sunkenness:** hard to resell; low salvage value.
- **Spillovers:** easy to copy (iPhone design, "The Cloner" of Facebook/Twitter/Groupon).
- **Synergies:** recombination of ideas drives innovation.

Sources:
- "One Job: Expectations and the Role of Intangible Investments," 15 Sep 2020. https://www.morganstanley.com/im/publication/insights/articles/article_onejob.pdf
- "Intangibles and Earnings: Improving the Usefulness of Financial Statements," 12 Apr 2022. https://www.morganstanley.com/im/publication/insights/articles/article_intangiblesandearnings_us.pdf
- "ROIC and Intangible Assets: A Look at How Adjustments for Intangibles Affect ROIC," 9 Nov 2022. https://www.morganstanley.com/im/publication/insights/articles/article_roicandintangibleassets_us.pdf
- ROIC paper (section 2 source).

---

## 4. Growth, ROIIC and the discount rate: the value driver math

### 4.1 Growth = reinvestment x return

```
g = reinvestment rate x ROIIC
Investment needed for growth g = NOPAT x g / ROIIC
Value (perpetual growth) = NOPAT x (1 - g/ROIIC) / (k - g)     <- "value driver" formula
```

Growth only creates value if ROIIC > k. At ROIIC = k the value is NOPAT / k regardless of growth. At ROIIC < k, faster growth destroys more value (overpriced acquisitions that are EPS-accretive are the classic case).

### 4.2 Warranted P/E by ROIIC and growth (Credit Suisse 2014; 8% cost of capital, all equity, 15-year value-creation period)

| Earnings growth \ ROIC | 4% | 8% | 16% | 24% |
|---|---|---|---|---|
| 4% | 7.1x | 12.5x | 15.2x | 16.1x |
| 6% | 3.3x | 12.5x | 17.1x | 18.6x |
| 8% | NM | 12.5x | 19.4x | 21.8x |
| 10% | NM | 12.5x | 22.4x | 25.7x |

Three lessons: (1) at ROIC = cost of capital the P/E is the commodity multiple at any growth rate (the treadmill); (2) above it, faster growth raises the multiple, and high-ROIC businesses are very sensitive to perceived growth; (3) below it, growth destroys value. Mauboussin's order of thinking: incremental return first, growth second.

### 4.3 Sensitivity results ("The Math of Value and Growth," 2020)

Base case: NOPAT growth 10%, ROIIC 20%, cost of equity 6.7%, 15-year explicit period then perpetuity.
- Cutting growth from 10% to 7% trims next year's earnings only about 2.7% but the warranted P/E about 23%. At a higher-growth starting point a 3-point cut lowers next-year earnings 2.6% but the P/E about 25%. The growth-to-P/E relationship is convex: "overreactions" to small earnings changes can be rational.
- ROIIC tells you how much must be invested to grow. Higher ROIIC means more cash left over, so a higher multiple at the same growth.
- Duration: firms that can invest a lot at high returns have long-duration equity and are more sensitive to discount rate changes.
- The market P/E follows an inverted U against real rates (1881-2020): low multiples at very low and very high real yields.

### 4.4 Asset growth and returns

Firms with the fastest asset growth tend to deliver lower shareholder returns (they dip into lower-return projects). Capital Allocation (2025) notes asset growth is a blunt proxy because it ignores internally generated intangibles.

Sources:
- "What Does a Price-Earnings Multiple Mean?" (2014), section 1 source.
- "The Math of Value and Growth" (2020), section 1 source.

---

## 5. MEROI: market-expected return on investment

**Definition.** The discount rate at which the present value of the incremental NOPAT inflows (each year's NOPAT change capitalized) equals the present value of the investment outflows (discounted at the cost of capital), using the cash flows implied by today's price. It is close in spirit to modified IRR and measures how high the market has set the bar.

**Three steps:**
1. Build a DCF that solves for the current stock price (reverse DCF).
2. Discount the investment stream at the cost of capital.
3. Solve for the rate that equates the PV of capitalized NOPAT increments to that investment PV.

**SVA view (Rappaport).** PVGO = sum of shareholder value added each year = PV of FCF plus change in PV of continuing value. Equivalently PV(incremental NOPATs, capitalized) minus PV(investments).

Worked example: NOPAT $100 growing 8%, ROIIC 25%, k 7%. Value $2,230.8 = steady state $1,428.6 + PVGO $802.2; MEROI 16.2%.

**Microsoft from mid-2003 (with hindsight on actual results):** unadjusted MEROI 27.1%; after capitalizing intangibles (Hulten parameters) 18.1%. Both far above the 9.5% cost of equity used. Yet the hindsight value ($28.56 a share) was only about 9% above the mid-2003 price ($26.15): the market had already priced most of that excellence in, which is why great businesses are not automatically great stocks.

**Why not ROIIC?** For 8% NOPAT growth and k = 7%:

| CAP (yrs) \ ROIIC | 5% | 7% | 15% | 25% | 50% |
|---|---|---|---|---|---|
| 5 | 5.3% | 7.0% | 12.8% | 18.5% | 29.3% |
| 10 | 5.4% | 7.0% | 11.8% | 16.2% | 24.0% |
| 15 | 5.6% | 7.0% | 11.1% | 14.8% | 21.0% |
| 20 | 5.7% | 7.0% | 10.6% | 13.7% | 19.0% |
(table entries are MEROI)

ROIIC overstates the economic return above the cost of capital and understates it below; the gap widens with longer CAP. ROIIC captures only the "dividend" part of value added and misses the change in continuing value.

**SG&A capitalization and MEROI** (S&P 500-like setup: 6% growth, 40% ROIIC, k 7%, 5-yr amortization, 10-yr CAP): MEROI 14.9% at 15% capitalized, 10.0% at 30%, 7.4% at 40%, 5.1% at 50%. MEROI hits the cost of capital at about 42% capitalized. Capitalizing more raises the steady state and lowers the PVGO, so it lowers the return the market needs.

**Other return measures ranked:** ROE is badly distorted (leverage, buybacks; Home Depot had negative equity in fiscal 2020). ROIC is the best accounting measure because of its clean numerator. IRR misleads with interim cash flows (a $75 investment returning $25/yr for 5 years shows 20% IRR, but only about 14% if interim cash is reinvested at 7%).

Sources:
- Mauboussin and Callahan, "Market-Expected Return on Investment: Bridging Accounting and Valuation," 14 Apr 2021. Page: https://www.morganstanley.com/im/en-us/institutional-investor/insights/consilient-observer/market-expected-return-on-investment.html ; PDF: https://www.morganstanley.com/im/publication/insights/articles/article_marketexpectedreturnoninvestment_en.pdf
- Original concept: Mauboussin and Schay, "Where's the Bar? Introducing Market-Expected Return on Investment," CSFB Frontiers of Finance, 2001 (not retrieved).

---

## 6. Expectations Investing (Mauboussin and Rappaport, 2nd ed. 2021)

### 6.1 Core idea

Stock prices are the best available signal of what the market expects. Instead of forecasting cash flows and comparing to price, start from the price, read the implied expectations, and ask whether they are more likely to be revised up or down. Excess returns come from correctly anticipating revisions. "One job" (2020): exploit gaps between expectations and fundamentals, like spotting mispriced odds on a tote board rather than picking the best horse.

### 6.2 Value drivers (Rappaport's framework)

Cash flow and value are fully determined by:
1. Sales growth rate
2. Operating profit margin
3. Cash tax rate
4. Incremental fixed capital investment rate (capex net of depreciation per $1 of sales change)
5. Incremental working capital investment rate (per $1 of sales change)
6. Cost of capital
7. Market-implied forecast period (how long the market expects value-creating investment; "value growth duration")

Incremental investment rate example (Capital Allocation 2025): working capital up $200 on a $1,000 sales increase gives 20%; capex $500 minus depreciation $200 on the same sales change gives 30%. The same per-$1-of-sales logic applies to M&A net of divestitures and to capitalized intangibles. Microsoft five years to fiscal 2025: M&A 77.7%, intangibles 35.3%, fixed capital 107.9%, working capital -11.3%. Cisco: M&A 464.9%, intangibles 81.9%, fixed capital -6.5% (below maintenance), working capital -29.0%.

### 6.3 The expectations infrastructure

Value triggers (what moves) feed value factors (how) which set value drivers (what the model needs):

| Value trigger | Value factors | Value drivers affected |
|---|---|---|
| Sales | Volume; price and mix; operating leverage; economies of scale | Sales growth, operating margin |
| Operating costs | Cost efficiencies | Operating margin |
| Investments | Investment efficiencies | Incremental fixed and working capital rates |

Operating leverage and scale economies make margins rise with sales; price/mix changes affect both growth and margin. Use the infrastructure for scenario and sensitivity analysis.

### 6.4 The three-step process

1. **Estimate price-implied expectations (PIE).** Reverse DCF: use consensus near-term value drivers and a cost of capital, then extend the forecast period until the model reproduces today's price. The result is the market-implied forecast period (the book's case study: Domino's Pizza).
2. **Identify expectations opportunities.** Use historical results, PIE, competitive strategy analysis and scenarios. Find the **turbo trigger**: the value trigger whose plausible range moves value the most. Usually sales, because sales changes ripple through margins and investment, but sometimes costs or investment efficiency. Method: set a high and low range for sales growth from history, competitive analysis and base rates, translate through the value factors into margins and investment, and compute the value range.
3. **Buy, sell or hold.** Convert scenarios into an expected value; act only when the gap between price and expected value is a sufficient after-tax margin of safety. Larger discounts give higher excess returns and faster convergence; sell when price exceeds expected value by enough to cover taxes and costs. Base rates and loss aversion are inputs.

### 6.4b What a price can and cannot tell you (synthesis of the market-implied-expectations literature, Dec 2026)

- A price is one equation: it fixes (expected cash flows, discount rate) only jointly. In constant growth it fixes r - g; one point of error in k is one point of error in implied growth.
- Implied quantities measured in years (CAP, half-life) have unbounded sensitivity near the steady-state bound. In the book's Domino's case, k 5.36% gives 8 years, 4.86% gives 4, 5.86% gives 11; terminal inflation 0-2.4% gives 14 to 2 years. Prefer the implied permanent return (linear in price, exists for every price; `lens.py implied-rho`) or the growth the price needs.
- Base rates for ROIC: a persistent share of about 25% of today's excess over the class mean, a transitory part with persistence ~0.55 (half-life about a year), fitted to Nissim and Penman (2001). Whether the persistent part is permanent cannot be learned from five lags.
- Markets have underpaid persistent profitability (Novy-Marx 2013; Asness et al. 2019): a rule that sells everything priced above the base rate would have been short quality.
- Expected abnormal return = your forecast of the market's revision. With a gap that closes geometrically (lambda a year), alpha = (1 - varrho x lambda) x kappa x gap, kappa = share of the measured gap that is real (0.03-0.25 in the paper's examples). A 30% measured gap is worth roughly 0.1-2 points a year (`lens.py gap-return`).
- Protocol: mechanical core first, judgment as an overlay that may shrink or veto a position but not enlarge it until a pooled, scored record (proper scoring rule on recorded probabilities) beats the core.

### 6.5 Threshold margin (from Rappaport, *Creating Shareholder Value*)

The minimum operating margin on incremental sales that just earns the cost of capital, so growth neither adds nor destroys value. Standard form (reconstructed from Rappaport's framework; verify against the book before publishing):

```
Incremental threshold margin =
    (incremental fixed + working capital investment rate) x k
    -------------------------------------------------------
              (1 + k) x (1 - cash tax rate)
```

If the expected incremental margin exceeds the threshold, growth creates value; below it, growth destroys value. This is the operating-margin version of "ROIIC must beat WACC."

### 6.6 Other chapters relevant to a ROIC investor

- **Competitive strategy chapter** (Porter, Greenwald, Christensen, value pools, game theory, moats, disruption) to judge whether PIE is plausible.
- **Real options** for flexibility a DCF misses (Shopify case); stock-based compensation analysis revised.
- **Physical, service and knowledge businesses** show different value-factor patterns: physical firms are capital-intensive and rivalrous; service firms rely on people and relationships with high reinvestment needs; knowledge firms rest on intangibles where excludability matters.
- **M&A:** focus on cash-flow value, not EPS accretion; deal structure; synergies; **shareholder value at risk (SVAR)** (section 9).
- **Buybacks:** the golden rule (section 9) and the "value conservation principle".
- **New chapter 12:** sources of expectations opportunities, including macro shocks, management changes, regulation, litigation, stock splits and capital issuance.

### 6.7 Ten rules (from the book site)

Follow the cash; forget earnings and P/E as determinants; read the expectations in the price; look for causes of revisions; focus on the value trigger with the biggest impact; use competitive strategy analysis; buy at sufficient discounts to expected value; sell at sufficient premiums; do not ignore missing value determinants (intangibles, real options); heed issuance and buyback signals.

Sources:
- Mauboussin and Rappaport, *Expectations Investing: Reading Stock Prices for Better Returns*, Revised and Updated, Columbia Business School Publishing, 2021. Book site: https://expectationsinvesting.com/ ; chapter summaries: https://expectationsinvesting.com/the-book ; process and rules: https://expectationsinvesting.com/about ; tutorials and reverse-DCF spreadsheets: https://expectationsinvesting.com/tutorials
- CFA Institute review (2022): https://rpc.cfainstitute.org/blogs/enterprising-investor/2022/book-review-expectations-investing
- Turbo trigger description: Shortform summary https://www.shortform.com/pdf/expectations-investing-pdf-michael-j-mauboussin-and-alfred-rappaport (secondary)
- Alfred Rappaport, *Creating Shareholder Value*, revised ed., Free Press, 1998 (threshold margin; book not retrieved).

---

## 7. The neglected value driver: competitive advantage period and fade (April 2026)

The newest framework paper. It says CAP (how long new investments earn above the cost of capital) is the least measured of the three value levers, and gives a method to measure the market-implied CAP.

### 7.1 Persistence and fade

```
Expected ROIC = r x (current ROIC - average ROIC) + average ROIC
fade rate f   = 1 - annual persistence factor (derived from 5-year correlations)
```

Use 5-year correlations, not 1-year ones (1-year correlations include noise and overstate fade; for consumer discretionary the 1-year r compounded predicts 0.19 over five years vs 0.37 observed).

**Implied fade rate in ROIC by sector, US, 1970-2024** (min $250m sales):

| Sector | 5-yr correlation | Annual persistence | Fade rate |
|---|---|---|---|
| Consumer staples | 0.59 | 0.90 | 0.10 |
| Health care | 0.37 | 0.82 | 0.18 |
| Consumer discretionary | 0.37 | 0.82 | 0.18 |
| Information technology | 0.33 | 0.80 | 0.20 |
| Materials | 0.31 | 0.79 | 0.21 |
| Industrials | 0.31 | 0.79 | 0.21 |
| Communication services | 0.28 | 0.78 | 0.22 |
| Energy | 0.18 | 0.71 | 0.29 |
| Utilities | 0.16 | 0.70 | 0.30 |
| Average | | 0.79 | 0.21 |

A fade of 0.20 is equivalent to a full spread for about 5 years (1/f) and then zero.

**Persistence over time:** 5-year correlations 0.45 (1970s), 0.39 (1980s), 0.31 (1990s), then 0.38 (2000s) and 0.37 (2010s). Large companies have had consistently higher persistence since the mid-1980s. Explanations: less entry since about 2000 (incumbent-friendly regulation per Gutierrez and Philippon), heavy proprietary software spending by "superstar" firms (Bessen), slower technology diffusion, lower mobility (small caps becoming mid/large halved after 2000; large staying large rose from 75-80% to about 90%). About half of US public companies earned a positive ROIC-WACC spread across 1970-2024 firm-years. IT sector aggregate ROIC 19.0% vs median 10.8%: a few giants carry the sector.

### 7.2 Four terminal value models

```
Gordon growth:   Value = FCF / (k - g)
Value driver:    Value = NOPAT x (1 - g/r) / (k - g)          (r = ROIIC)
Perpetuity:      Value = NOPAT / k                             (r = k; growth adds nothing)
Fade (Holland):  Value = [NOPAT(1 - g/r)/(k - g) - NOPAT/k] x (1-f)(k-g) / [1 + k - (1-f)(1+g)]  +  NOPAT/k
```

Read the fade model as: terminal value = steady state (no moat) + moat value x persistence.

With r = 15%, k = 7%, g = 2.5%, NOPAT $100:

| Fade | Meaning | Terminal value | Above perpetuity |
|---|---|---|---|
| 0.0 | Perpetual value creation | $1,898.1 | $433.8 |
| 0.1 | Above-average sustainability | $1,583.4 | $119.1 |
| 0.2 | Average | $1,526.8 | $62.5 |
| 0.3 | Below average | $1,503.1 | $38.8 |
| 1.0 | No value creation in terminal period | $1,464.3 | $0 |

Terminal value is often 70% or more of value when the explicit horizon is 10 years or less. Typical explicit horizons: 3 yrs sell-side, 5 yrs buy-side and corporates, 10 yrs bankers.

### 7.3 Steps to measure market-implied CAP

1. Place the company in its life-cycle stage (cash-flow-sign method, section 8.6). CAP analysis fits growth and maturity (about two-thirds of companies). Introduction and decline stages call for real options / viability analysis or liquidation-style Gordon models.
2. Use consensus value drivers for the next few years plus a market-based cost of capital (Damodaran's monthly ERP is a practical input).
3. Reality-check the implied ROIIC of those drivers; it becomes r in the fade model.
4. Long-term growth = expected inflation (St. Louis Fed 10-year expected inflation); few firms justify more.
5. Pick a sector or industry fade rate.
6. Extend the explicit period until the model hits today's price: that length is the market-implied CAP. Most growth and maturity companies land between 5 and 20 years.
7. Judge plausibility with base rates, scenarios (driven by the expectations infrastructure) and competitive analysis. Analyst earnings forecasts lean optimistic, especially with high fixed costs or decline.

Three reality checks on the explicit-period FCF: (a) sales growth vs base rates; (b) sensible sensitivity/scenario ranges; (c) implied ROIIC.

**Microsoft example (31 Mar 2026, about $370/share):** 11% NOPAT CAGR after consensus years, 9% investment growth, 2.5% terminal growth, fade 0.20 (IT), ROIIC near 17% at the end; market-implied CAP about 17-18 years. Sales growth is its turbo trigger.

Sources:
- Mauboussin and Callahan, "The Neglected Value Driver" (competitive advantage period), Consilient Observer, 14 Apr 2026. https://www.morganstanley.com/im/publication/insights/articles/article_theneglectedvaluedriver_ltr.pdf
- Earlier treatment: Mauboussin and Johnson, "Competitive Advantage Period: The Neglected Value Driver," Credit Suisse First Boston, 1997 (not retrieved).

---

## 8. Base rates: the outside view for forecasts

### 8.1 Sales growth (The Base Rate Book, 2016; top 1,000 global companies by market cap, 1950-2015, inflation-adjusted)

Full universe, distribution of compound sales growth:

| Statistic | 1-yr | 3-yr | 5-yr | 10-yr |
|---|---|---|---|---|
| Mean | 14.8% | 8.1% | 6.9% | 5.8% |
| Median | 5.8% | 5.4% | 5.2% | 4.9% |
| Std dev | 275% | 18.7% | 12.3% | 8.0% |
| Share growing 0-5% | 20.6% | 25.2% | 28.8% | 34.2% |
| Share growing >20% (sum of bins) | 17.3% | 11.9% | 8.5% | 4.5% |

Growth falls with size. Median 10-year real sales CAGR by starting sales: $0-325m 9.8%; $325-700m 6.7%; $700m-1.25bn 5.7%; $1.25-2bn 5.1%; $2-3bn 4.5%; $3-4.5bn 4.1%; $4.5-7bn 3.7%; $7-12bn 3.2%; $12-25bn 2.7%; >$25bn 1.8%; >$50bn 1.1%.

Probability of 20%+ annual real growth for 10 years: about 18.1% for firms starting under $325m of sales, about 3.0% for $1.25-2bn, and essentially zero (well under 1%) above $25bn. In 2016 no company with $100bn+ base sales had ever grown in the mid-teens for a decade. Amazon then did it (about 27.6% for six years to 2022), which Mauboussin uses ("The Impact of Intangibles on Base Rates," 2021) to argue reference classes shift when intangibles change scalability; base rates are a starting point, not a cap.

Sales growth persistence is weak: correlation 0.16 over three-year periods and 0.14 over five-year periods (US, 1950-2025, per the 2026 paper). Of US firms that grew 20%+ a year for three years, just over 30% kept that pace the next three years and 22% saw sales shrink. Of those above 44%, roughly 1 in 5 sustained it. Median sales growth tracks US GDP (r = 0.66).

### 8.2 ROIC quintile transitions and shareholder returns (Russell 3000, 1990-2022, three-year windows)

Transition rates (beginning quintile rows, ending quintile columns, 5 = best):

| Start \ End | 5 | 4 | 3 | 2 | 1 |
|---|---|---|---|---|---|
| 5 (best) | 48% | 19% | 11% | 8% | 15% |
| 4 | 22% | 31% | 21% | 14% | 12% |
| 3 | 11% | 23% | 29% | 23% | 13% |
| 2 | 8% | 15% | 25% | 33% | 19% |
| 1 (worst) | 12% | 11% | 14% | 22% | 41% |

Annualized 3-year TSR by transition:

| Start \ End | 5 | 4 | 3 | 2 | 1 |
|---|---|---|---|---|---|
| 5 (best) | 20% | 7% | 0% | -4% | -11% |
| 4 | 25% | 14% | 6% | 0% | -10% |
| 3 | 28% | 18% | 10% | 2% | -6% |
| 2 | 28% | 20% | 14% | 6% | -5% |
| 1 (worst) | 33% | 23% | 15% | 8% | -3% |

Reading: a high ROIC alone is not an edge (buying by starting quintile gave similar risk-adjusted returns for four of five quintiles; only the bottom lagged). The edge is anticipating **change** in ROIC versus what the price implies. Staying in the top quintile still paid 20%/yr; dropping out of it was costly. The top 2019 quintile had average adjusted ROIC of 28% and its 2022 distribution was lower on average.

### 8.3 Profitability persistence by sector

CFROI (HOLT, global, 1983-2015), four-year correlation and the mean it reverts to: consumer staples 0.78 (median 8.1%), consumer discretionary 0.67, health care 0.64, industrials 0.62, utilities 0.57, telecom 0.55, IT 0.50, financials 0.43, materials 0.41, energy 0.35 (median 5.0%).

Operating margin (top 1,000 global, 1950-2015), five-year correlation: consumer staples 0.89, health care 0.74, consumer discretionary 0.73, industrials 0.72, telecom/materials/IT/energy about 0.62. Slow-fade sectors (staples, health care) justify higher multiples for the same spread; fast-fade sectors (IT, energy) less.

Market-implied CAP research (Brett Olsen, cited 2014): about 8 years on average 1976-2007, roughly 5 years for very competitive industries to 15 for stable ones. HOLT's "eCAP" criteria for long-CAP firms: high starting CFROI, slow fade, low CFROI volatility, restrained asset growth.

### 8.4 Regression toward the mean, visual rule

ROIC quintiles formed in 2013 (and 2016) converge substantially within five to ten years. Some firms start high and get better; regression is a population tendency. Model your view, but anchor on the base rate.

### 8.5 Aggregate economics (Capital Allocation 2025; Measuring the Moat 2024)

- Average adjusted ROIC for US companies 1970-2024: 9.2%; average adjusted NOPAT growth 7.9%; real invested capital growth 4.3% a year. Because ROIC exceeds growth, corporate America generates more cash than it reinvests, hence buybacks and cash piles (excess cash averaged 5.8% of assets; at end-2024 the top 10 firms held a quarter of it).
- Within-industry ROIC variance exceeds across-industry variance: industry does not decide a firm's fate.
- Variance decomposition of performance: company effects matter most, then industry and CEO effects; year effects least. Models explain under half the variance.

### 8.6 Life cycle stages (Dickinson cash-flow-sign method, US 1985-2023, adjusted cash flow statements)

| Stage | ROIC | Median age since founding | Since IPO | 3-yr sales growth | Share of sample |
|---|---|---|---|---|---|
| Introduction | -2.8% | 15 | 5.2 | 12.7% | 7.4% |
| Growth | 10.6% | 19 | 5.1 | 12.0% | 38.2% |
| Maturity | 11.2% | 37 | 9.2 | 6.3% | 36.1% |
| Shake-out | 3.8% | 33 | 10.1 | 4.6% | 6.6% |
| Decline | -12.0% | 19 | 8.1 | 5.6% | 11.7% |

Stage signs: introduction (operations out, investing out, financing in); growth (operations in, investing out, financing in); maturity (operations in, investing out, financing out); decline (operations out, investing in). Adjustments: move SBC to financing, intangible investment to investing, drop marketable securities trades. Companies can move backward (Apple went to decline in 1997-98, back to growth with the iPod, maturity 2012-2025). Value-weighted excess returns 1990-2024 (Puhan et al.): introduction 1.8% a year (Sharpe 0.07), growth 9.0% (0.51), maturity 9.7% (0.71, best), shake-out 9.4%, decline 10.5% (highest volatility). Spread of ROIC over WACC is high at IPO and narrows to about year five (not the textbook inverted U by age).

### 8.7 Corporate demography (Birth, Death, and Wealth Creation, 2023; CAP paper 2026)

- US listed companies: about 4,800 (1976), peak 7,300+ (1996), about 4,200 (2022).
- Public companies have a half-life of roughly 10 years; about half delist within 10 years. Average listing life (1926-2025) 11.7 years, median 6.8; about 9% of companies listed in early 2026 were over 50 years old.
- Bessembinder: nearly 60% of US stocks over a century failed to beat one-month T-bills; about 2% of firms created over 90% of net wealth.
- Valuation implication: perpetuity terminal values ignore mortality; model end states explicitly. Portfolio implication: either own the index to capture skew, or concentrate in firms with the traits of long-CAP winners.

Sources:
- Mauboussin, Callahan, Majd, "The Base Rate Book: Integrating the Past to Better Anticipate the Future," Credit Suisse, 26 Sep 2016 (mirror). https://josephnoko.com/wp-content/uploads/2024/04/The-Base-Rate-Book-Michael-Mauboussin.pdf
- "The Impact of Intangibles on Base Rates," 23 Jun 2021. https://www.morganstanley.com/im/publication/insights/articles/article_theimpactofintangiblesonbaserates.pdf
- "ROIC and the Investment Process," 6 Jun 2023 (section 2 source).
- "Trading Stages in the Company Life Cycle," 26 Sep 2023. https://www.morganstanley.com/im/publication/insights/articles/article_tradingstagesinthecompanylifecycle.pdf
- "Birth, Death, and Wealth Creation," 25 Jul 2023. https://www.morganstanley.com/im/publication/insights/articles/article_birthdeathandwealthcreation.pdf
- "The Neglected Value Driver," 14 Apr 2026 (section 7 source).

---

## 9. Measuring the Moat (2024 edition, third version after 2002 and 2016)

Goal: a grounded view of the magnitude and sustainability of a company's ROIC versus WACC. Buffett: moats are always widening or narrowing, even when hard to see.

### 9.1 Why strategy matters

- Stock price = steady state + expected value creation; shifts in competitive position drive big expectation revisions (Blockbuster vs Netflix). Companies that keep ROIC above WACC longer than priced in become "compounders" and outperform risk models.
- Morningstar moat ratings (wide = advantage expected 20+ years, narrow 10-20, none) covered 1,600+ companies in 2024; about 17% wide, rest split roughly evenly.
- Microeconomics: under perfect competition price equals marginal cost (including cost of capital) and ROIC = WACC. Economic profit requires market power (price above marginal cost, the "markup"). Firms add value by raising willingness to pay (shift demand), lowering cost (shift supply), or both.

### 9.2 Industry analysis ("lay of the land")

- **Industry map:** suppliers left, customers right, regulators, labor, tariffs, potential entrants; list players by market share.
- **Profit pool:** where economic profit sits along the value chain (airline example).
- **Market share instability:** Greenwald's measure = average absolute change in share across players over 3-5 years. Stable shares favor sustainable value creation.
- **Concentration** and **industry structure classification** into six types, each with its own playbook: emerging (product-market fit, entry timing, switching costs), growing (penetration, scale, new products, geography), mature (process innovation, pricing, selective consolidation, service), declining (seek dominance, defend a niche, milk, or divest), fragmented (roll-ups: scale, local management, incentives), network-based (winner-take-all: seed one side, partnerships, liquidity).
- **Five forces**, with emphasis on threat of entry and rivalry.

### 9.3 Barriers that protect incumbents (Porter's seven)

Supply-side scale economies; capital requirements; demand-side benefits of scale (network effects); customer switching costs (direct, indirect, psychological; plus asset specificity: site, physical, dedicated, human); incumbency advantages independent of size (precommitment contracts, quasi-contracts like "every day low prices," licenses and patents, learning curve: Wright's law, about 20% fewer labor hours per doubling of cumulative output); unequal access to distribution; restrictive government policy.

Key quantitative link: **minimum efficient scale (MES) vs total addressable market (TAM)** tells you how many firms can earn their cost of capital; combine with share instability (high MES share and stable shares = daunting for entrants). Scale is always relative to rivals.

Modern twist: superstar firms invest heavily in proprietary software (US firms spend over $200-300bn a year), letting them combine scale economies with differentiation and slowing diffusion to rivals.

### 9.4 Disruption and dis-integration

Christensen: sustaining innovations improving faster than customers need them invite low-end or new-market disruption; incumbents rationally flee or ignore segments. Watch shifts from vertical to horizontal industry structure.

### 9.5 Firm-specific analysis

- **Value stick** (Brandenburger and Stuart; Oberholzer-Gee): willingness to pay (WTP) > price > cost > willingness to sell (WTS). Firm value = price minus cost (including capital cost); consumer surplus = WTP minus price; supplier/employee surplus = cost minus WTS. Sustainable strategies grow the whole stick.
- **Raise WTP:** network effects (direct, indirect/complements, platforms; only 43 of 252 would-be platforms succeeded in one study), cheaper complements (Android given away), status, experience goods, reduced search costs, habit, lock-in and switching costs (total switching cost includes what a rival must pay to acquire the customer).
- **Lower WTS:** better terms with suppliers and employees (a culture that lets you pay less, data sharing that lowers supplier costs).
- **Production advantages:** unique inputs (patents), higher productivity, geographic clustering, learning curve, lower invested capital needs, economies of scope.
- **Consumer advantages + production advantages together** (Greenwald: customer captivity plus scale) are the strongest combination.
- **Value chain analysis** (Porter, Magretta's four steps): map the industry chain; compare the focal firm's chain; find activities that drive price; find activities that drive cost (Southwest Airlines: one aircraft type, point-to-point, no frills, each with trade-offs). Operational effectiveness is sameness; strategic positioning is difference.
- **Disaggregated ROIC** reveals whether the advantage is cost leadership (turnover) or differentiation (margin).
- **Government:** tariffs, regulation scenarios, industrial policy, antitrust, tax, IP protection.
- **Firm interaction:** game theory for pricing and capacity, Colonel Blotto for resource allocation, "linking and leveraging" to expand frontiers.
- **Brands:** valuable only if they raise WTP (status: Tiffany vs Costco ring example; risk reduction: Munger's Wrigley gum) or lower WTS, or get "hired" for a job to be done.

### 9.6 The checklist (condensed, from the paper's appendix)

- Does the company earn ROIC above WACC? Is ROIC rising, falling or stable, and why? What share of the price is future value creation?
- Industry ROIC level, trend and variance; industry markup trend.
- Aggregate economic profit and its evolution; market share history and stability; concentration change; structure category.
- Supplier leverage and ability to pass on cost increases; buyer leverage and how informed buyers are; substitutes; source and size of switching costs.
- History of entry and exit; an entrant's decision tree; incumbents' aggressiveness; asset specificity; MES and its link to TAM and to share changes; network effect strength; precommitments; licenses and patents; learning curve; regulation shaped by incumbents.
- Rivalry: tacit coordination on price and capacity, frequency of interaction, a leader protecting structure, demand variability, similarity of firms' incentives and horizons, fixed costs, industry growth.
- Disruption: susceptibility; sustaining innovation outpacing demand; incumbents fleeing segments; vertical vs horizontal shift.
- Firm: value chain mapped and compared; points of difference; does it raise WTP (network effects, complements, prestige, habit, search cost, lock-in type) rather than just using pricing power; does it lower WTS; unique inputs; productivity vs peers; geographic clustering; learning curve gains; less capital than rivals; scope economies; culture creating employee surplus; consumer plus production advantages; captivity plus scale; where barriers sit on the value stick; does disaggregated ROIC show cost or differentiation advantage.
- Government: tariffs, regulation scenarios, industrial policy, antitrust, tax/trade/labor/IP.
- Interaction: game theory, Colonel Blotto, linking and leveraging.
- Brand: raises WTP how, lowers WTS how, gets hired for which job.

Sources:
- Mauboussin and Callahan, "Measuring the Moat: Assessing the Magnitude and Sustainability of Value Creation," Consilient Observer, 15 Oct 2024. Page: https://www.morganstanley.com/im/en-us/institutional-investor/insights/consilient-observer/measuring-the-moat.html ; PDF: https://www.morganstanley.com/im/publication/insights/articles/article_measuringthemoat.pdf
- 2016 Credit Suisse edition (mirror): https://www.safalniveshak.com/wp-content/uploads/2017/01/Measuring-the-Moat-Mauboussin-2016.pdf
- "Market Share," 15 Sep 2022. https://www.morganstanley.com/im/publication/insights/articles/article_marketshare.pdf
- "Increasing Returns," 30 Jan 2024 (forms of increasing returns: division of labor / scale, monopolistic competition and trade, learning curves, positive feedback / network effects, idea-based endogenous growth; hallmarks are rising ROIC and high share; adjusted for intangibles, the rise in ROIC and markups since 1980 is much smaller). https://www.morganstanley.com/im/publication/insights/articles/article_increasingreturns.pdf

---

## 10. Capital allocation: results, analysis and assessment (Nov 2025 edition)

The CEO's most important job; the goal is long-term value per share. Buffett: a CEO retaining 10% of net worth a year for ten years has deployed over 60% of the capital at work.

### 10.1 Sources and uses (US, 1970-2024)

- Internal cash funds most investment; companies added debt steadily and retired equity on net (even after SBC). Debt to total capital (book debt / book debt + market equity) was 15% in 2024 vs a 26% long-run average.
- A firm needs outside capital when it grows faster than its incremental ROIC; fine if ROIC beats the cost of capital (Walmart: 33% annual TSR in its first 15 public years while doing so).
- 2024 total deployment about $7.5tn. Shares of sales: M&A averaged about 7% (20% in 1998, 1% in 1980; 2024 $1.4tn, 5.8%); investment SG&A ex-R&D 9.3% (1970) to 10.1% (2024), with R&D intangible spend 10.2% to 13.4%; capex 8.8% (1970) to 6.3% (2024); buybacks 4.6% of sales in 2024 and rose from 0.1x to 1.3x dividends 1970-2024.
- M&A growth is about five times as volatile as capex; buybacks about six times as volatile as dividends.
- Market reaction ranking (cumulative abnormal returns): spin-offs, divestitures, dividend initiations, buybacks, debt prepayment, capex and some intangible investment are positive; R&D and M&A for the buyer roughly neutral; equity issuance negative.

### 10.2 M&A framework

- 9 in 10 public companies did a deal in the 1990s-2000s. Average premium about 30% (1980-2024). Buyer stock fell on 60% of 1,267 deals (1995-2018), average -1.6%. Positive initial reactions (40% of deals) averaged +7.7%; negative ones -7.8%; 57% of positive and 65% of negative reactions persisted after a year. Buyer hit rates improved: 36% (1995-2002), 40%, 44% (2011-2018).
- Reference classes that do better: cash over stock; operational (bolt-on) over transformational; companies with dedicated M&A teams; lower premiums; geographically close and private targets; losers of contested deals beat winners.
- EPS accretion is irrelevant to value: in 95 deals (2015-16) the most common outcome (45) was EPS-accretive and negative stock reaction.
- **Sirower's formula:** NPV of deal = PV of synergies - premium. Quick test: after-tax cost synergy guidance / cost of capital vs premium. Only 36% of companies met or beat cost synergy targets and 17% revenue synergy targets (McKinsey).
- **SVAR (shareholder value at risk):** cash deal = premium / buyer market cap ($200 / $2,000 = 10%); stock deal = premium / (buyer + seller value including premium) ($200 / $3,000 = 6.7%). Measures the size of the bet if synergies are zero; paying with stock shares the risk and signals less confidence.
- Five questions on announcement: How material? Operational or transformational? Cash or stock signal? Likely market reaction? How to update after the reaction?

### 10.3 Buybacks

- Three schools: **fair value** (steady buying through cycles; supports the free cash flow hypothesis), **intrinsic value** (buy only when undervalued; best for continuing holders), **accounting-driven** (EPS targets, offsetting SBC dilution; 76% of CFOs cite EPS, 68% SBC offset; over a third of recent buybacks offset SBC).
- **Golden rule** (Rappaport and Mauboussin): repurchase only when the stock trades below expected value and no better investment exists.
- Buybacks transfer wealth; they do not create it at the firm level. Example: $100,000 firm, 1,000 shares, $20,000 returned. At $200 price (2x value) continuing holders lose $11.11/share; at $50 (half of value) they gain $33.33/share; a dividend is neutral (taxes aside).
- CFOs are poorly calibrated (50-80% call their stock undervalued in a typical quarter; the most common valuation method is price vs historical highs and lows).
- Signal strength: completed programs, tender offers or Dutch auctions (rare, strongest, especially debt-funded), large size, high insider ownership with no insider selling. Open-market buying is the weakest signal.
- EPS effect of a buyback depends on the P/E vs the after-tax cost of funds; not always accretive.
- Shareholder yield (dividends + buybacks / market cap) explains returns better than either alone; gross yield rose from 27% to 38% of the cost of equity 1970-2024.
- **Issuing and retiring at once** ("Which One Is It?", 2024): if management believes price differs from value, issuing (SBC) and buying back at the same time means one of the two actions destroys value for continuing holders. Buffett 2023: repurchases should be price-dependent.

### 10.4 Dividends

Equivalent to buybacks under strict assumptions, but managers treat them as sticky commitments: over 60% of CFOs would not cut a dividend to fund a value-creating project; those who would want about 19% ROIC. Share of companies paying dividends: about 7 in 10 in the late 1970s, 3 in 10 by 2002, back to about 4 in 10 in 2016 and again in 2024.

### 10.5 How to assess management (four parts)

1. **Past spending patterns:** the incremental investment rates per $1 of sales change (section 6.2); payout mix; inflection points (Microsoft capex tripled fiscal 2022-2025 for Azure; Mondelez freed about $6bn of working capital, cash conversion cycle from 39 days in 2013 to -30 days in 2024).
2. **ROIC and ROIIC:** level, trend, peers, rolling 3- or 5-year ROIIC; know that rising ROIIC can be transitory operating leverage.
3. **Governance and incentives:** a "North Star of value"; a stated governing objective; agency costs (empire building, risk aversion, short horizons: nearly 80% of financial executives would pass on a value-creating project to make near-term earnings); pay design (index options to peers; tie unit pay to unit value drivers and "leading indicators of value"); SBC (US 2024 SBC $314bn vs gross buybacks $1.1tn; about 7% of sales for the smallest firms vs 1% for the largest); time horizon (an optimal horizon above peers lifts ROA from 3.3% to 4.6% in one study).
4. **Five principles** (McTaggart, Kontes, Mankins, plus Mauboussin's fifth):
   1. Zero-based capital allocation (what capital and headcount does this strategy need, starting from zero; overcome inertia).
   2. Fund strategies, not projects (a high-return project inside a failing strategy is still bad; beware the institutional imperative).
   3. No capital rationing, but earn sufficient returns: capital is not "scarce but free"; all capital has an opportunity cost; SBC is a real cost.
   4. Zero tolerance for bad growth: cut losers, value quitting, divest when the business is worth more to someone else.
   5. Know the value of your assets and act when price and value diverge enough to beat frictions (buy, sell, or usually do nothing).

CFO behavior (John Graham survey): hurdle rates average about 600 basis points over the cost of capital; overprecise forecasts; sticky decisions; simple rules; CAPM dominates.

### 10.6 Capital allocation checklist (condensed)

Past spending (operating uses vs payouts; how financed; management's framework; changes in mix; new management's intent; who decides and how capital budgeting works); ROIC and ROIIC (level, trend, peers, multi-period ROIIC and why it moves); governance and incentives (North Star, governing objective, agency costs, pay metrics and size, pay influencing buybacks, time horizon); five principles (zero-based, strategy funding, no rationing but adequate returns, no bad growth, act on price vs value).

### 10.7 Cost of capital context

- "Cost of Capital" (2023): WACC from CAPM (risk-free + beta x ERP) or factor models; Damodaran's implied ERP as the practical input; observable risk prices (credit spreads, implied volatility) as cross-checks; 10-year default base rates about 2% for investment grade vs 23% for speculative grade; leverage example showing firm value unchanged under Modigliani-Miller without taxes; APV for changing capital structures.
- "Cost of Capital and Capital Allocation" (2024): in the easy-money era (2009-2021, 10-year Treasury 2.3% vs 5.0% in 1996-2008) companies did not lower hurdle rates, did not invest more or hold less cash as theory predicts; hurdle rates sit far above market-based WACC; buybacks will add less to EPS growth now that multiples and rates are higher.

Sources:
- Mauboussin and Callahan, "Capital Allocation: Results, Analysis, and Assessment," Consilient Observer, 5 Nov 2025. Page: https://www.morganstanley.com/im/en-us/institutional-investor/insights/consilient-observer/capital-allocation.html ; PDF: https://www.morganstanley.com/im/publication/insights/articles/article_capitalallocation.pdf
- "Which One Is It? Equity Issuance and Retirement," 24 Jul 2024. https://www.morganstanley.com/im/publication/insights/articles/article_whichoneisitequityissuanceretirement.pdf
- "Cost of Capital," 15 Feb 2023. https://www.morganstanley.com/im/publication/insights/articles/article_costofcapital.pdf
- "Cost of Capital and Capital Allocation," 28 Feb 2024. https://www.morganstanley.com/im/publication/insights/articles/article_costofcapitalandcapitalallocation.pdf
- "Cash Holdings: Data, Theory, and Alternatives," 5 Aug 2025. https://www.morganstanley.com/im/publication/insights/articles/article_consilient-observer-cash-holdings_ltr.pdf
- Older: "Disbursing Cash to Shareholders: Frequently Asked Questions about Buybacks and Dividends," Credit Suisse, May 2014 (not retrieved); "Clear Thinking about Share Repurchase," Legg Mason, 2006 (not retrieved).

---

## 11. Multiples and the DCF mindset

### 11.1 Everything is a DCF model (2021)

- Any stake in a cash-generating asset (public stock, VC, buyout, bonds, real estate, your house) is valued by discounted cash flow; multiples are shorthand with buried assumptions. Assets without cash flows (art, gold) are outside the frame.
- Surveys of about 2,000 analysts: P/E used 88% of the time, EV/EBITDA 77%; DCFs often have 70-80%+ of value in a continuing value set by an EBITDA multiple, so they are multiples in disguise.
- John Burr Williams: old methods include the same factors implicitly; better to make them explicit and debate them.
- Asset value is not a way out: replacement and market values are themselves PVs of cash flows.
- Practical stance: you "earn the right" to use a multiple when you can tie it to the value drivers. Best use of a DCF: ask what you must believe to justify today's price.

### 11.2 Valuation multiples (2024)

- Multiples compare a long-term numerator (price, EV) with a short-term denominator (one year of earnings) and ignore the investment needed to produce growth.
- Same P/E, different EV/EBITDA (Walmart 25.5x and 13.3x vs Apple 25.4x and 20.1x, March 2024) because of profitability, net debt vs net cash, and tax rate.
- **Depreciation factor** = EBITDA / EBIT (1.3 consumer discretionary, 1.8 utilities, 1.4 overall in 2023). Low factors go with positive ROIC-WACC spreads. At equal value, a firm with factor 1.2 trades at 8.8x EBITDA and one with 1.6 at 6.6x (NOPAT $100, k 7.6%).
- Amortization of acquired intangibles rose from about 2% to about 20% of D&A over four decades (13% in 2007 to 21% in 2023).
- Non-GAAP earnings are mostly informative (Berkshire's GAAP swings vs operating earnings) but adding back SBC is not acceptable.
- Market pays the most for high spread plus high growth, then high spread with low growth, then high growth with low spread, least for low both. Stocks trading below warranted multiples (set by fundamentals) earn excess returns.

Sources:
- "Everything Is a DCF Model: A Mantra for Valuing Cash-Generating Assets," 3 Aug 2021. https://www.morganstanley.com/im/publication/insights/articles/article_everythingisadcfmodel_us.pdf
- "Valuation Multiples: What They Miss, Why They Differ, and the Link to Fundamentals," 23 Apr 2024. https://www.morganstanley.com/im/publication/insights/articles/article_valuationmultiples.pdf
- 2014 P/E paper (section 1).

---

## 12. Supporting models that sharpen ROIC and ROIIC work

### 12.1 Maintenance vs growth investment ("Underestimating the Red Queen," 2022)

- Firms (like organisms in Geoffrey West's growth curves) shift spending from growth to maintenance as they mature; if you underestimate maintenance you overestimate growth.
- Inflation and obsolescence make depreciation understate true maintenance (Peddireddy: the gap predicts write-downs; falling prices can do the opposite).
- **Greenwald method:** growth capex = (5-yr average net PP&E / sales) x change in sales; maintenance capex = total capex - growth capex. Example: ratio 0.30 x $200 sales increase = $60 growth; $150 capex - $60 = $90 maintenance.
- Mauboussin extends it to intangibles and M&A: for Microsoft (five years to fiscal 2021) total net assets (tangible plus capitalized intangibles plus acquired) averaged about 132% of sales; growth about 38% and maintenance about 62% of total investment. Write-downs distort the ratio.

### 12.2 Stock-based compensation (2023)

- SBC is a real expense and also a financing transaction (sell shares, pay staff). Treating it as an expense or as dilution gives the same per-share value if done consistently; adding it back without counting dilution overstates value (worked example: equity $750, 25 shares, $30/share either way).
- SBC was about 15-20% of operating cash flow for S&P 500 tech companies (2020) and higher for young firms. Analysts who do not expense SBC have higher, more biased targets. Heavy SBC users had lower TSR on average (driven mostly by small caps).

### 12.3 Total addressable market (Credit Suisse 2015)

TAM = revenue a firm could earn with 100% share of a market it can serve while creating value. Triangulate with (1) bottom-up population x product x conversion, (2) a diffusion model (Bass coefficients of innovation and imitation) for size and adoption pace, (3) base rates as a reality check on growth. Link to MES (section 9.3).

### 12.4 Customer economics (2021, revised 2023)

Basic unit of analysis for subscription and customer businesses: customer lifetime value = PV of cash flows from a customer while active minus acquisition cost (CAC). Drivers: retention/churn, repeat purchase pace, order size, cost to serve, discount rate. Example: Trupanion 98.71% monthly retention (1.29% churn), payback about 20 months; median monthly churn across a handful of industries about 5.5%. LTV/CAC ratios often mislead without the cash-flow detail; CAC rises and value per customer falls as a market moves along the adoption curve.

### 12.5 Public vs private (2020) and wealth transfers

Fewer listed firms, more private equity; buyouts are about 13-15% of M&A volume (peak 31% in 2007) and over 20% of M&A delistings since 2000 vs under 2% before. Private markets have weaker price discovery ("optimists can buy, pessimists cannot sell").

Sources:
- "Underestimating the Red Queen: Measuring Growth and Maintenance Investments," 27 Jan 2022. https://www.morganstanley.com/im/publication/insights/articles/article_underestimatingtheredqueen.pdf
- "Stock-Based Compensation: Unpacking the Issues," 18 Apr 2023. https://www.morganstanley.com/im/publication/insights/articles/article_stockbasedcompensation.pdf
- Mauboussin and Callahan, "Total Addressable Market: Methods to Estimate a Company's Potential Sales," Credit Suisse, 1 Sep 2015 (mirror). https://strawman.com/member/uploads/objects/55/ff4dd2946e4c06eb09aec2c537921b21f7afff.pdf
- "The Economics of Customer Businesses," 2021, V2 2023. https://www.morganstanley.com/im/publication/insights/articles/article_theeconomicsofcustomerbusinessesV2_us.pdf
- "Public to Private Equity in the United States: A Long-Term Look," 4 Aug 2020. https://www.morganstanley.com/im/publication/insights/articles/articles_publictoprivateequityintheusalongtermlook_us.pdf

---

## 13. Turning it into a ROIC / ROIIC workflow (synthesis for a compounding portfolio)

This section is our synthesis of the papers above, not a Mauboussin text.

1. **Standardize ROIC.** One house definition: NOPAT = EBITA x (1 - cash tax rate) with lease interest added back; operating invested capital with cash above 2% of sales stripped out; goodwill and impairments added back; intangibles capitalized with industry parameters (Iqbal et al. or Hulten). Record both "as reported" and "economic" ROIC (the Microsoft 34%-94% table shows why).
2. **Track the margin, not the level.** 3- and 5-year rolling ROIIC, alongside operating leverage (change in NOPAT / change in sales) to separate durable efficiency from cyclical leverage.
3. **Check growth funding.** Reinvestment rate x ROIIC should reconcile with the company's growth. If growth exceeds ROIIC, it needs outside capital; check it is still above WACC.
4. **Decompose.** NOPAT margin vs capital turnover to name the moat (differentiation vs cost). Long-lasting high ROIC is mostly margin-driven.
5. **Reverse-engineer the price.** Consensus drivers, market WACC, inflation-level terminal growth, sector fade rate (staples 0.10 to utilities 0.30). Solve for market-implied CAP; compare with the moat checklist answer to "how long."
6. **Base-rate every forecast.** Sales growth by size decile and prior growth; ROIC quintile transition odds (48% of top-quintile firms stay there over three years, 15% fall to the bottom).
7. **Find the turbo trigger** and set scenario ranges for it, then compute expected value; act only with a margin of safety.
8. **Score capital allocation** with the incremental investment rates, the buyback school, the M&A reference classes (SVAR, premium vs synergy), the governance questions and the five principles.
9. **Escalate on moat narrowing.** The papers' core warning: high ROIC is common knowledge and priced; the return comes from ROIC (or CAP) changing relative to what the price implies. A negative change in competitive position is exactly the revision that hurts.

---

## 14. Interviews and lectures (secondary, for voice and recent emphasis)

- Capital Allocators with Ted Seides, "Pattern Recognition and Public Markets" (ep. 370) and other episodes. https://tedseides.libsyn.com/michael-mauboussin-pattern-recognition-and-public-markets-ep370 ; https://www.capitalallocators.com/podcast/active-challenges-rational-decisions-and-team-dynamics
- Masters in Business (Bloomberg), "Michael Mauboussin on How to Read Stock Prices," Dec 2021. https://www.bloomberg.com/news/audio/2021-12-17/michael-mauboussin-on-how-to-read-stock-prices-podcast
- The Investor's Podcast TIP421, "Expectations Investing." https://www.theinvestorspodcast.com/podcast/page/144/expectations-investing-w-michael-mauboussin/
- Tim Ferriss Show episode with Mauboussin. https://tim.blog/?p=66693
- Consilient Observer series index (all papers): https://www.morganstanley.com/im/en-us/institutional-investor/insights/series/consilient-observer.html

Interviews were not transcribed for this brief; they reinforce the same themes (expectations, base rates, multiples as shorthand, investing vs speculating).

---

## 15. Source access notes

- morganstanley.com and eatonvance.com PDFs return HTTP 403 to automated tools (Akamai). Full texts were read from Internet Archive copies of the same morganstanley.com PDF URLs (web.archive.org/web/<timestamp>id_/<url>).
- Not retrieved: "Calculating Return on Invested Capital" (Credit Suisse 2014, shareholderforum mirror failed); "Capital Allocation" Credit Suisse 2015; "Disbursing Cash to Shareholders" (2014); "Clear Thinking about Share Repurchase" (Legg Mason 2006); a standalone M&A paper (the 2025 Capital Allocation paper and *Expectations Investing* ch. 10 cover M&A instead); "Total Shareholder Returns" (2024; archived PDF corrupt); "Where's the Bar?" (2001 MEROI original); Rappaport's *Creating Shareholder Value* text (threshold margin formula reconstructed, flagged for verification); "Competitive Advantage Period: The Neglected Value Driver" (1997 original); behindthebalancesheet.com library (links resolve to a JavaScript Dropbox folder).
