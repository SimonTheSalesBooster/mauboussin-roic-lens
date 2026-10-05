# Michael J. Mauboussin: Complete Bibliography + ROIC/ROIIC Gap-Fill

Compiled 2026-10-05 for a compounding portfolio run on ROIC and ROIIC. All summaries are paraphrased in our own words; read the originals via the links.

## Sources swept, and what each gave

| Source | Status | What it yielded |
|---|---|---|
| michaelmauboussin.com (official site, live) | OK | Complete works archive (317 items: 181 research reports, 52 articles/interviews/talks, 52 videos, 32 audio), indexed by Kevin Gee with thanks to Mayur Jain. This is the backbone of the table below. |
| Morgan Stanley Counterpoint Global Insights page | Listing page blocked (HTTP 403 to scripts/fetchers); individual PDFs readable in a normal browser | 48 Counterpoint Global papers 2020-2026, all cross-checked against the site archive. The 2024-2026 PDFs were read in full in a browser for the gap-fill. |
| 12mv2 mirror (12mv2.files.wordpress.com) | OK | Open mirror of nearly every pre-mid-2024 paper (Legg Mason, Credit Suisse, BlueMountain, early Counterpoint). Most table URLs point here because it is the stable public copy. |
| Behind the Balance Sheet library | OK | No per-paper list: a single Dropbox folder of Credit Suisse-era Mauboussin papers (https://www.dropbox.com/sh/vf5czcn5s96rl3v/AADOAk5gTho7LODNq2Z3qZxqa?dl=0). Everything we could identify there is already in the table. |
| awesome-value-investing (GitHub) | OK | One Mauboussin link: "What Does a Price-Earnings Multiple Mean?" (Mauboussin and Callahan, Credit Suisse 2014), mirrored at https://www.parijatgarg.org/blog/wp-content/uploads/2020/04/What-does-a-price-earnings-multiple-mean-Mauboussin-and-Callahan.pdf. Already in the table. |
| Columbia Business School faculty page | Blocked (403) | Bio facts confirmed via his own site: adjunct professor of finance at Columbia since 1993, Dean's Award for Teaching Excellence in 2009 and 2016; chairman emeritus of the Santa Fe Institute. |

**Career eras:** Credit Suisse First Boston (equity research, 1992-2004) -> Legg Mason Capital Management (chief investment strategist, 2004-2013) -> Credit Suisse (head of global financial strategies, 2013-2018) -> BlueMountain Capital (director of research, 2018-2019) -> Morgan Stanley Investment Management, Counterpoint Global (head of Consilient Research, 2020-present). Dan Callahan, CFA, has been co-author on most papers since the Credit Suisse years.

**Count catalogued:** 181 research papers (MS 48, Credit Suisse 50, CSFB 44, Legg Mason 34, BlueMountain 5) + 52 articles, journal pieces, book excerpts and interviews = **233 written items**, plus 5 books.

**Topic tags** are assigned by keyword (one primary tag per paper). Treat them as a starting filter, not a final classification. Dates come from the paper's own date stamp where available, otherwise the year.

---

## Gap-fill: the 12 most ROIC/ROIIC-relevant papers, 2022-2026 (newest first)

### 1. Opportunities and Expectations: The Present Value of Growth Opportunities in Valuation (June 18, 2026)
URL: https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_opportunitiesandexpectations_ltr.pdf

**Core model.** Split any stock price into two pieces: (a) **steady-state value**, today's earnings capitalized as a perpetuity, and (b) **PVGO**, the present value of future value-creating investments (Stewart Myers' term). PVGO% = (price - steady-state value) / price. It is a direct read of how much ROIC-above-cost-of-capital growth the market has already paid for.
- Market version: steady-state P/E = 1 / cost of equity. At an 8.75% cost of equity the "no value creation" P/E is about 11.4, against a market P/E near 21.9 at the time of writing.
- Company version: steady-state equity = NOPAT / WACC minus net debt. Worked example: NOPAT $100, WACC 8%, net debt $250, equity value $1,500 -> steady state $1,000 -> PVGO 33%.

**Empirical numbers.**
- S&P 500, 1961-2025: PVGO averaged about 35% of price (steady state about 65%). Near zero in 1974 and 2011, peaks around 1999-2001, well above average at end-2025.
- Lowest PVGO quartile was followed by about 11.6% a year 10-year TSR, highest quartile by about 7.6%. The correlation is only moderate (r about -0.26). Useful at extremes, poor as a timing tool.
- US stocks over $1bn, 1990-2024: the lowest PVGO quintile delivered a median 5-year TSR of about 8.7% vs about 5.0% for the highest. Low-minus-high half spread was positive in about 90% of years and averaged about 2.6 points a year. It beat the classic price-to-book value factor by about 2.3 points a year over the same span.
- Case notes: Microsoft PVGO went from 85% (1999) to -53% (2012). Amazon's end-2025 PVGO was its lowest since its 1997 IPO.

**Practical questions for a holding.** What % of today's price is PVGO? Does our ROIIC and reinvestment runway justify that %? Is a low PVGO a value trap (core business decaying) or a mispricing?

### 2. Competitive Advantage Period: The Neglected Value Driver (April 14, 2026)
URL: https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_theneglectedvaluedriver_ltr.pdf (a 1997 CSFB original with the same title is also in the table)

**Core model.** Value creation = how much you can invest x the spread (ROIC minus cost of capital) x **for how long** (CAP). CAP is the period over which *new* investment still earns above the cost of capital. Their simplified Miller-Modigliani formula:
`Value = NOPAT / WACC + [Investment x (ROIC - WACC) x CAP] / [WACC x (1 + WACC)]`
- Term 1 is the steady-state ("commodity") value. Term 2 is PVGO, the "franchise" value.
- If **ROIIC = WACC, growth adds nothing**. If the spread is negative, growth destroys value. The paper uses ROIIC as the reality check on every forecast.
- **Market-implied CAP**: use consensus value drivers and a sensible cost of capital. Fade ROIIC toward the cost of capital at empirical rates in the terminal period. Then lengthen the explicit forecast until the model matches today's price. Most companies land at **5-20 years**. Worked example: Microsoft (Mar 31, 2026) implied about 17-18 years. This illustrates the method; it is not a recommendation.

**Empirical numbers.**
- The terminal value usually makes up 70%+ of value in models with a 10-year or shorter explicit horizon.
- About two of three US public companies are in the growth or maturity stages, where CAP analysis fits. Introduction and decline stages are better handled with real options.
- Four terminal-value methods (Gordon growth, value driver, perpetuity, fade) give the same answer when terminal ROIIC = WACC. The fade model sits between the two boundary cases (no excess returns vs excess returns forever).
- Long-term inflation is a sensible proxy for terminal growth.
- ROIC fade by industry, 1970-2024: the average persistence factor is about 0.80 (fade about 0.20 a year), with a range of 0.10-0.30.
  - Slowest fade (about 0.10-0.11): consumer staples retail, food/beverage/tobacco, household products.
  - Middle: software (about 0.22), semis (about 0.25).
  - Fastest (about 0.29-0.30): energy, telecom, utilities.
- ROIC dispersion is larger within industries than across them, so peer multiples can mislead.

**Practical questions.** What CAP is the price implying? Does our moat analysis support a longer or shorter CAP than that? Which way is the moat trending (widening or narrowing)? Is ROIIC holding up on the margin?

### 3. Capital Allocation: Results, Analysis, and Assessment, updated (November 5, 2025)
URL: https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_capitalallocation.pdf

**Core model.** Management's main job is to raise long-term value per share. The paper maps where US corporate money comes from (mostly internal cash flow) and where it goes: M&A, investment SG&A excluding R&D, and capex are the biggest uses. It then grades eight uses on their record of creating value: M&A, investment SG&A, capex, R&D, working capital, divestitures, dividends and buybacks. It closes with a checklist.

**Key evidence.** In a study of capital reallocation across business units, only 38 of 5,760 observations (under 1%) reallocated as much as was optimal. Inertia (status quo bias, escalation of commitment) leaves value on the table.

**Checklist (paraphrased).**
- Map past spending and how it was financed.
- Track the level and trend of ROIC, ROIC vs peers, and **ROIIC over several periods to catch change at the margin**.
- Look for a "north star" of value per share and a stated governing objective.
- Test pay plans for EPS-driven behavior, especially around buybacks.
- Apply five principles: zero-based budgeting that overcomes inertia, funding strategies rather than projects, and related tests.

### 4. Cash Holdings: Data, Theory, and Alternatives (August 5, 2025)
URL: https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_consilient-observer-cash-holdings_ltr.pdf

**Core model.** Cash earns less than the cost of capital, so it drags on ROIC. But it buys flexibility. The question is how much excess cash (cash beyond operating needs, which they assume is about 2% of sales in aggregate) a company should hold.

**Empirical numbers (US, excluding financials).**
- Cash/total assets averaged 7.5% over 1970-2024: 5.8% in 1970-2000 vs 9.7% in 2001-2024, and 9.0% at end-2024. That is about $2.5tn, roughly 4.7% of market cap.
- Excess cash is concentrated: 10 companies hold about a quarter of it and 67 hold about half.
- The main driver is the rise of intangible investment. Intangibles are poor collateral, so these firms hold cash instead of borrowing. Cash vs R&D intensity correlates at about 0.94 across sectors.
- Sector medians: healthcare about 39% of assets, IT about 23%, utilities under 1%.
- SBC rose from 0.2% of sales (2006) to 1.3% (2024). By life-cycle stage it is about 14% of sales in the introduction stage, 2.2% in growth and 0.7% in maturity.
- Theories covered: precautionary motive, tax management (less relevant after the 2017 TCJA), optionality, and agency costs.

**Practical questions.** When computing ROIC, separate operating cash from excess cash. Ask whether the cash pile is a war chest for real high-ROIIC opportunities or an agency problem.

### 5. Which One Is It? Equity Issuance and Retirement (July 24, 2024)
URL: https://www.morganstanley.com/im/publication/insights/articles/article_whichoneisitequityissuanceretirement.pdf

**Core model.** Capital allocation is buy low, sell high. If management believes price differs from value, it cannot be right both when it issues stock (SBC, stock-funded M&A) and when it buys stock back at the same time. One of the two actions transfers wealth away from ongoing holders.
- **Time-weighted return (TSR) vs dollar-weighted return (IRR)** captures those wealth transfers.
- Example 1: issue shares at $200, price falls back to $100. TSR is 0%, but the dollar-weighted return is about -26.8%.
- Example 2: buy back shares at $50, price recovers to $100. Dollar-weighted return is about +13.3%.

**Empirical numbers.**
- US equity issuance 2000-2023 was about $9.7tn: 58% for M&A, 22% SBC, 20% seasoned offerings. Retirements were about $14tn.
- Russell 3000 companies with sales over $1bn, 2021-2023, sorted by SBC/sales (median 0.8%) and buybacks/market cap (median 1.5%). Average annual TSR by quadrant:

| | Low buybacks | High buybacks |
|---|---|---|
| Low SBC | 9.4% | **13.7%** (best) |
| High SBC | **-0.1%** (worst) | 5.3% |

- In surveys, 50-80% of CFOs say their own stock is undervalued.

**Practical questions.** Net out SBC before crediting a buyback. Are buybacks tied to price vs value, or just to offsetting dilution or managing EPS?

### 6. Valuation Multiples: What They Miss, Why They Differ, and the Link to Fundamentals (April 23, 2024)
URL: https://12mv2.files.wordpress.com/2024/04/24-04-23-valuation-multiples__what-they-miss-why-they-differ-and-the-link-to-fundamentals.pdf

**Core model.** Multiples are shorthand for a DCF: a long-term value divided by a short-term snapshot. They hide investment needs.
- Two firms with the same EPS level and growth but different ROICs deserve different P/Es. Warranted P/E rises with ROIC when growth is positive.
- Starting from Gordon growth, Value = FCF / (WACC - g) with FCF = NOPAT - investment and investment = growth / ROIC. That gives warranted EV/EBITDA, P/E and EV/Sales as functions of ROIC, growth and WACC.
- The **depreciation factor** (EBITDA/EBIT) explains why capital-intensive businesses deserve lower steady-state EV/EBITDA multiples.
- Expensing intangibles has made earnings less informative. Non-GAAP earnings are informative on average but need scrutiny.

**Practical question.** For each holding, back out the ROIC x growth combination its multiple implies, and check it against what the business actually earns.

### 7. Cost of Capital and Capital Allocation: Investment in the Era of "Easy Money" (February 28, 2024)
URL: https://12mv2.files.wordpress.com/2024/04/24-02-28-cost-of-capital-and-capital-allocation__investment-in-the-era-of-_easy-money_.pdf

**Core model.** In theory, a lower cost of capital should raise investment (more projects clear the hurdle) and leverage. In practice, executives use hurdle rates of roughly double their perceived cost of capital, keep conservative balance sheets and focus on EPS.

**Empirical comparison, 1996-2008 vs 2009-2021.**

| Measure | 1996-2008 | 2009-2021 |
|---|---|---|
| 10-year US Treasury yield | 5.0% | 2.3% |
| Cost of capital | 7.5% | 6.9% |
| S&P 500 TSR (CAGR) | 4.8% | 16.0% |
| Investment SG&A (% of sales) | 9.2% | 10.3% |
| M&A (% of sales) | 12.0% | 9.3% |
| Capex (% of sales) | 7.0% | 6.2% |
| Debt / total capital | 32.7% | 21.6% |
| Excess cash (% of assets) | 4.3% | 9.0% |
| Net buybacks | 0.7% | 1.6% |

Cheap money mostly went into buybacks that lifted EPS, not into new investment.

**Practical question.** Does management's hurdle rate track a realistic cost of capital, or is it so high that it turns down projects with high ROIIC?

### 8. Increasing Returns: Identifying Forms of Increasing Returns and What Drives Them (January 30, 2024)
URL: https://12mv2.files.wordpress.com/2024/04/24-01-30-increasing-returns__identifying-forms-of-increasing-returns-and-what-drives-them.pdf

**Core model.** Classic economics expects returns to fall toward the cost of capital, and tangible-heavy sectors do fade that way. Five forms of increasing returns can make ROIC *rise* with scale:
- supply-side economies of scale
- learning curves (one cited example: an 18% price decline for each doubling of cumulative output)
- network effects, including two-sided platforms
- positive feedback / demand-side lock-in
- related intangible-driven scale effects

Brian Arthur ties these to high up-front costs, network effects and lock-in. Intangibles scale faster than physical assets but are harder to protect and go obsolete faster.

**Practical question.** Is a holding's ROIIC above its average ROIC (increasing returns at work), or below it (the normal fade)?

### 9. Total Shareholder Return: Linking the Drivers of Total Returns to Fundamentals (October 24, 2023)
URL: https://12mv2.files.wordpress.com/2024/04/23-10-24-total-shareholder-return__linking-the-drivers-of-total-returns-to-fundamentals.pdf

**Core model.**
- TSR = net income growth + change in share count + change in P/E + the effect of reinvesting dividends.
- Value = steady-state value + future value creation. Historically about two-thirds of S&P 500 value came from the steady state.
- The steady-state P/E (1 / cost of equity) ranged from 5.1 (1981) to 17.7 (2020).
- High P/Es tend to drift down toward the steady-state P/E as the market saturates and competitors arrive, unless the company keeps returns high or finds new places to reinvest at high ROIIC.
- In a TSR calculation, dividends and buybacks are equivalent: both raise your percentage ownership.
- Value traps come from growth below average plus a contracting multiple.

**Practical question.** Break past TSR down into EPS growth, share count change and multiple change. Then ask which of those can repeat.

### 10. ROIC and the Investment Process: ROICs, How They Change, and Shareholder Returns (June 6, 2023)
URL: https://12mv2.files.wordpress.com/2024/04/23-06-06-roic-and-the-investment-process__roics-how-they-change-and-shareholder-returns.pdf

**Core model.** Excess returns come from correctly anticipating *changes* in ROIC, not from its level. Three tools:
- ROIC = NOPAT margin x invested-capital turnover. A high margin points to differentiation; high turnover points to cost leadership.
- The market rewards ROIC above WACC, especially when combined with growth.
- Measure regression toward the mean by sector.

**Empirical numbers (US, 1990-2022).**
- Buying any of the top four ROIC quintiles and holding three years gave similar risk-adjusted returns. Only the bottom quintile clearly lagged.
- **Changes in quintile drove returns.** Moving from the bottom ROIC quintile to the top over three years produced about 33% TSR; moving from top to bottom produced about -11%.
- About 12% of bottom-quintile companies reached the top within three years, and about 15% of top-quintile companies fell to the bottom. Staying in the same quintile was the most common outcome.
- Companies in the top quintile for ten straight years beat peers on both margin and turns, but margin mattered far more (aggregate NOPAT margin about 33% vs about 9% for the universe; turns about 1.3x vs 1.1x). Differentiation dominates sustained high ROIC.
- Adjusting for intangibles barely moves median ROIC but compresses the extremes.

**Practical questions.** Is ROIC rising or falling, and why? Is it margin-led or turns-led? How fast does this sector usually fade?

### 11. ROIC and Intangible Assets: A Look at How Adjustments for Intangibles Affect ROIC (November 9, 2022)
URL: https://12mv2.files.wordpress.com/2024/04/22-11-09-roic-and-intangible-assets__a-look-at-how-adjustments-for-intangibles-affect-roic.pdf

**Core model.** Most intangible investment is expensed, which understates both NOPAT and invested capital. The fix is to capitalize the investment part of R&D and SG&A and amortize it over a useful life, using the perpetual-inventory method.
- The common academic shortcut (Peters-Taylor): treat 100% of R&D and 30% of non-R&D SG&A as investment.
- The authors prefer industry-specific capitalization rates and useful lives (Iqbal, Rajgopal, Srivastava, Zhao). Amortization rate = 1 / useful life, so a 5-year life means 20% a year.

**Result (Russell 3000, non-financials).** Median and aggregate ROIC barely change, but dispersion shrinks a lot. Very high ROICs come down and very low ones go up.

**Practical question.** For asset-light compounders (software, brands), is reported ROIC overstating the moat? Recompute it with capitalized intangibles before trusting a 40%+ figure.

### 12. Underestimating the Red Queen: Measuring Growth and Maintenance Investments (January 27, 2022)
URL: https://12mv2.files.wordpress.com/2024/04/22-01-27-underestimating-the-red-queen__measuring-growth-and-maintenance-investments.pdf

**Core model.** Every dollar of capex and intangible SG&A/R&D has a *maintenance* part (needed just to keep current sales) and a *growth* part. Only the growth part should enter ROIIC and reinvestment-rate math. Using a Geoffrey West biology analogy, firms shift spending from growth to maintenance as they age, until growth stops.

**Empirical numbers.**
- Tangible investment as a share of sales has been flat to down for three decades. Intangible SG&A investment has risen steadily.
- Research by Peddireddy finds maintenance capex runs about 20% above D&A in aggregate. Understating maintenance capex predicts later write-offs and weak returns.
- A meaningful share of big-tech R&D is maintenance.
- Few companies disclose maintenance capex, except in energy, where maintenance is tied to replacing produced reserves.

**Practical questions.** Is "growth capex" really growth? Does the holding's ROIIC hold up once maintenance is set closer to 1.2x D&A?

**Also relevant, not summarized here:** Return on Invested Capital: How to Calculate ROIC and Handle Common Issues (Oct 6, 2022), Measuring the Moat (2024 update), Market Share (Sep 2022), Wealth Transfers (May 2022), Intangibles and Earnings (Apr 2022), Cost of Capital: A Practical Guide (Feb 2023), Stock-Based Compensation (Apr 2023), Birth, Death, and Wealth Creation (Jul 2023), Trading Stages in the Company Life Cycle (Sep 2023). Other agents are covering the core value-creation models; all of these are in the table.

---

## Books

**The Investing Mind: A Guide to the Principles and Processes of Successful Investing (2026).** His newest book. It centers on the ten attributes of successful investors, building on his 2016 "Thirty Years" paper. The emphasis is on how to think (process, calibration, base rates, handling feedback and losses) rather than what to buy. It draws on four decades in markets and three decades teaching at Columbia.

**Expectations Investing: Reading Stock Prices for Better Returns (with Alfred Rappaport; 2001, revised and updated 2021).** The core valuation playbook. Do not forecast value from scratch: reverse-engineer the cash-flow expectations (sales growth, margins, investment and the length of the forecast period, which is the market-implied CAP) already in the price. Then find which value trigger is most likely to drive a revision. It ties competitive strategy analysis to expectations and covers buybacks, M&A and real options through the same lens. For a ROIC/ROIIC investor, this is the book that turns the CAP and PVGO papers into a repeatable process.

**More Than You Know: Finding Financial Wisdom in Unconventional Places (2006; updated editions).** A collection of his short Legg Mason-era essays in four parts: investment philosophy (process over outcome), investor psychology, innovation and competitive strategy, and science and complexity (markets as complex adaptive systems, wisdom of crowds). 800-CEO-READ named it one of the 100 best business books of all time.

**Think Twice: Harnessing the Power of Counterintuition (2009).** Eight common decision errors and how to fix them, among them neglecting the outside view (base rates), tunnel vision, overreliance on experts, situational influence, mistaking skill for luck and missing reversion to the mean. A field manual for the decision-making side of the process.

**The Success Equation: Untangling Skill and Luck in Business, Sports, and Investing (2012).** Places activities on a luck-to-skill continuum and shows how to estimate where an activity sits. It explains the paradox of skill: as competitors converge in skill, luck decides more outcomes. Implications: rely on process measures where luck dominates, and expect stronger reversion to the mean the more luck is involved. That applies directly to how fast ROIC fades.

---

## Complete research bibliography (181 papers, newest first)

| # | Title | Date | Era | Topic | URL |
|---|---|---|---|---|---|
| 1 | Opportunities and Expectations: The Present Value of Growth Opportunities in Valuation | 2026-06-18 | Morgan Stanley | expectations | [link](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_opportunitiesandexpectations_ltr.pdf) |
| 2 | Competitive Advantage Period: The Neglected Value Driver | 2026-04-14 | Morgan Stanley | moat | [link](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_theneglectedvaluedriver_ltr.pdf) |
| 3 | The Wisdom of Crowds in Markets: Crowd Behavior in Prediction, Betting, and Stock Markets | 2026 | Morgan Stanley | market efficiency | [link](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_thewisdomofcrowds_ltr.pdf?1785943549889) |
| 4 | Bayes and Base Rates 2.0: How History Can Guide Our Assessment of the Future | 2026 | Morgan Stanley | base rates | [link](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_bayesandbaserates2_ltr.pdf) |
| 5 | Bayes and Base Rates: How History Can Guide Our Assessment of the Future | 2026 | Morgan Stanley | base rates | [link](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_bayesandbaserates_ltr.pdf?1771269433345) |
| 6 | Who Is On the Other Side? A Framework for Understanding Market (In)Efficiency | 2026 | Morgan Stanley | market efficiency | [link](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_whoisontheotherside.pdf?1771269430120) |
| 7 | Capital Allocation: Results, Analysis, and Assessment (Updated) | 2025-11-05 | Morgan Stanley | capital allocation | [link](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_capitalallocation.pdf?1771269427882) |
| 8 | Cash Holdings: Data, Theory, and Alternatives | 2025-08-05 | Morgan Stanley | ROIC | [link](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_consilient-observer-cash-holdings_ltr.pdf?1771269425542) |
| 9 | Drawdowns and Recoveries: Base Rates for Bottoms and Bounces | 2025 | Morgan Stanley | base rates | [link](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_drawdownsandrecoveries_ltr.pdf?1771269423548) |
| 10 | Probabilities and Payoffs: The Practicalities and Psychology of Expected Value | 2025 | Morgan Stanley | decision-making | [link](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_probabilitiesandpayoffs.pdf?1771269419434) |
| 11 | Which One Is It?: Equity Issuance and Retirement | 2024-07-24 | Morgan Stanley | capital allocation | [link](https://www.morganstanley.com/im/publication/insights/articles/article_whichoneisitequityissuanceretirement.pdf?1729042771985) |
| 12 | Valuation Multiples: What They Miss, Why They Differ, and the Link to Fundamentals | 2024-04-23 | Morgan Stanley | expectations | [link](https://12mv2.files.wordpress.com/2024/04/24-04-23-valuation-multiples__what-they-miss-why-they-differ-and-the-link-to-fundamentals.pdf) |
| 13 | Cost of Capital and Capital Allocation: Investment in the Era of "Easy Money" | 2024-02-28 | Morgan Stanley | expectations | [link](https://12mv2.files.wordpress.com/2024/04/24-02-28-cost-of-capital-and-capital-allocation__investment-in-the-era-of-_easy-money_.pdf) |
| 14 | Increasing Returns: Identifying Forms of Increasing Returns and What Drives Them | 2024-01-30 | Morgan Stanley | moat | [link](https://12mv2.files.wordpress.com/2024/04/24-01-30-increasing-returns__identifying-forms-of-increasing-returns-and-what-drives-them.pdf) |
| 15 | Charts From the Vault: Pictures to Ponder | 2024 | Morgan Stanley | decision-making | [link](https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_chartsfromthevaultpicturestoponder.pdf?1771269417616) |
| 16 | Measuring the Moat: Assessing the Magnitude and Sustainability of Value Creation | 2024 | Morgan Stanley | moat | [link](https://www.morganstanley.com/im/publication/insights/articles/article_measuringthemoat.pdf?1729042773098) |
| 17 | Stock Market Concentration: How Much Is Too Much? | 2024 | Morgan Stanley | market efficiency | [link](https://www.morganstanley.com/im/publication/insights/articles/article_stockmarketconcentration.pdf?1729042767278) |
| 18 | Pattern Recognition: Opportunities and Limits | 2023-12-13 | Morgan Stanley | expectations | [link](https://12mv2.files.wordpress.com/2024/04/23-12-13-pattern-recognition__opportunities-and-limits.pdf) |
| 19 | Total Shareholder Return: Linking The Drivers of Total Returns to Fundamentals | 2023-10-24 | Morgan Stanley | expectations | [link](https://12mv2.files.wordpress.com/2024/04/23-10-24-total-shareholder-return__linking-the-drivers-of-total-returns-to-fundamentals.pdf) |
| 20 | Trading Stages in the Company Life Cycle | 2023-09-26 | Morgan Stanley | moat | [link](https://12mv2.files.wordpress.com/2024/04/23-09-26-trading-stages-in-the-company-life-cycle.pdf) |
| 21 | Birth, Death, and Wealth Creation: Why Investors Need to Understand Corporate Demographics | 2023-07-25 | Morgan Stanley | moat | [link](https://12mv2.files.wordpress.com/2024/04/23-07-25-birth-death-and-wealth-creation__why-investors-need-to-understand-corporate-demographics.pdf) |
| 22 | ROIC and the Investment Process: ROICs, How They Change, and Shareholder Returns | 2023-06-06 | Morgan Stanley | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/23-06-06-roic-and-the-investment-process__roics-how-they-change-and-shareholder-returns.pdf) |
| 23 | Stock-Based Compensation: Unpacking the Issues | 2023-04-18 | Morgan Stanley | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/23-04-18-stock-based-compensation__unpacking-the-issues.pdf) |
| 24 | Confidence: Methods to Assess Confidence Under Uncertainty | 2023-03-22 | Morgan Stanley | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/23-03-22-confidence__methods-to-assess-confidence-under-uncertainty.pdf) |
| 25 | Cost of Capital: A Practical Guide to Measuring Opportunity Cost | 2023-02-15 | Morgan Stanley | expectations | [link](https://12mv2.files.wordpress.com/2024/04/23-02-15-cost-of-capital__a-practical-guide-to-measuring-opportunity-cost.pdf) |
| 26 | Capital Allocation: Results, Analysis, and Assessment | 2022-12-15 | Morgan Stanley | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/22-12-15-capital-allocation__results-analysis-and-assessment.pdf) |
| 27 | ROIC and Intangible Assets: A Look at How Adjustments for Intangibles Affect ROIC | 2022-11-09 | Morgan Stanley | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/22-11-09-roic-and-intangible-assets__a-look-at-how-adjustments-for-intangibles-affect-roic.pdf) |
| 28 | Return on Invested Capital: How to Calculate ROIC and Handle Common Issues | 2022-10-06 | Morgan Stanley | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/22-10-06-return-on-invested-capital__how-to-calculate-roic-and-handle-common-issues.pdf) |
| 29 | Market Share: Understanding Competitive Advantage Through Market Power | 2022-09-15 | Morgan Stanley | moat | [link](https://12mv2.files.wordpress.com/2024/04/22-09-15-market-share__understanding-competitive-advantage-through-market-power.pdf) |
| 30 | Good Losses, Bad Losses: All Losses Are Not Created Equal | 2022-07-20 | Morgan Stanley | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/22-07-20-good-losses-bad-losses__all-losses-are-not-created-equal.pdf) |
| 31 | New Business Boom and Bust: How Capitalism Experiments | 2022-06-15 | Morgan Stanley | moat | [link](https://12mv2.files.wordpress.com/2024/04/22-06-15-new-business-boom-and-bust__how-capitalism-experiments.pdf) |
| 32 | Wealth Transfers: Redistribution of Value via Capital Allocation | 2022-05-10 | Morgan Stanley | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/22-05-10-wealth-transfers__redistribution-of-value-via-capital-allocation.pdf) |
| 33 | Intangibles and Earnings: Improving the Usefulness of Financial Statements | 2022-04-12 | Morgan Stanley | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/22-04-12-intangibles-and-earnings__improving-the-usefulness-of-financial-statements.pdf) |
| 34 | Feedback: Information as a Basis for Improvement | 2022-03-16 | Morgan Stanley | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/22-03-16-feedback__information-as-a-basis-for-improvement.pdf) |
| 35 | Underestimating the Red Queen: Measuring Growth and Maintenance Investments | 2022-01-27 | Morgan Stanley | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/22-01-27-underestimating-the-red-queen__measuring-growth-and-maintenance-investments.pdf) |
| 36 | Categorizing for Clarity: Cash Flow Statement Adjsutments to Improve Insight | 2021-10-06 | Morgan Stanley | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/21-10-06-categorizing-for-clarity__cash-flow-statement-adjustments-to-improve-insight.pdf) |
| 37 | Turn and Face the Strange: Overcoming Barriers to Change in Sports and Investing | 2021-09-08 | Morgan Stanley | moat | [link](https://12mv2.files.wordpress.com/2024/04/21-09-08-turn-and-face-the-strange__overcoming-barriers-to-change-in-sports-and-investing.pdf) |
| 38 | Everything Is a DCF Model: A Mantra for Valuing Cash-Generating Assets | 2021-08-03 | Morgan Stanley | expectations | [link](https://12mv2.files.wordpress.com/2024/04/21-08-03-everything-is-a-dcf-model__a-mantra-for-valuing-cash-generating-assets.pdf) |
| 39 | The Impact of Intangibles on Base Rates | 2021-06-23 | Morgan Stanley | base rates | [link](https://12mv2.files.wordpress.com/2024/04/21-06-23-the-impact-of-intangibles-on-base-rates.pdf) |
| 40 | The Economics of Customer Businesses: Calculating Customer-Based Corporate Valuation | 2021-05-19 | Morgan Stanley | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/21-05-19-the-economics-of-customer-businesses__calculating-customer-based-corporate-valuation.pdf) |
| 41 | Market-Expected Return on Investment: Bridging Accounting and Valuation | 2021-04-14 | Morgan Stanley | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/21-04-14-market-expected-return-on-investment__bridging-accounting-and-valuation.pdf) |
| 42 | WACC and Vol: Valuatoin for Companies with Real Options | 2020-12-21 | Morgan Stanley | expectations | [link](https://12mv2.files.wordpress.com/2024/04/20-12-21-wacc-and-vol__valuation-for-companies-with-real-options.pdf) |
| 43 | One Job: Expectations and the Role of Intangible Investments | 2020-09-15 | Morgan Stanley | expectations | [link](https://12mv2.files.wordpress.com/2024/04/20-09-15-one-job__expectations-and-the-role-of-intangible-investments.pdf) |
| 44 | Public to Private Equity in the United States: A Long-Term Look | 2020-08-04 | Morgan Stanley | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/20-08-04-public-to-private-equity-in-the-united-states__a-long-term-look.pdf) |
| 45 | The Math of Value and Growth: Growth, Return on Capital, and the Discount Rate | 2020-06-09 | Morgan Stanley | expectations | [link](https://12mv2.files.wordpress.com/2024/04/20-06-09-the-math-of-value-and-growth__growth-return-on-capital-and-the-discount-rate.pdf) |
| 46 | Myth Busting, Popular Delusions, and the Variant Perception | 2020-05-20 | Morgan Stanley | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/20-05-20-myth-busting-popular-delusions-and-the-variant-perception.pdf) |
| 47 | Dispersion & Alpha Conversion: How Dispersion Creates the Opportunity to Express Skill | 2020-04-14 | Morgan Stanley | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/20-04-14-dispersion-alpha-conversion__how-dispersion-creates-the-opportunity-to-express-skill.pdf) |
| 48 | BIN There, Done That: How to Reduce the Sources of Forecasting Error | 2020-03-19 | Morgan Stanley | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/20-03-19-bin-there-done-that__how-to-reduce-the-sources-of-forecasting-error.pdf) |
| 49 | Looking for Easy Games in Bonds | 2019-04-16 | BlueMountain | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/19-04-16-looking-for-easy-games-in-bonds.pdf) |
| 50 | Who Is On the Other Side? You Need Good BAIT to Land a Winner | 2019-02-12 | BlueMountain | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/19-02-12-who-is-on-the-other-side__you-need-good-bait-to-land-a-winner.pdf) |
| 51 | What Does an EV/EBITDA Multiple Mean? | 2018-09-13 | BlueMountain | expectations | [link](https://12mv2.files.wordpress.com/2024/04/18-09-13-what-does-an-ev-ebitda-multiple-mean.pdf) |
| 52 | Procyclicality and Its Extremes | 2018-06-26 | BlueMountain | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/18-06-26-procyclicality-and-its-extremes.pdf) |
| 53 | How Well Do You Compare? | 2017-12-20 | BlueMountain | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/17-12-20-how-well-do-you-compare.pdf) |
| 54 | Winning the Easy Game: Skill and the Ability to Extract Value | 2017-06-11 | Credit Suisse | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/17-06-11-winning-the-easy-game__skill-and-the-ability-to-extract-value.pdf) |
| 55 | Assembling a Dream Team: How Gender Diversity Can Strengthen Your Team | 2017-05-11 | Credit Suisse | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/17-05-11-assembling-a-dream-team__how-gender-diversity-can-strengthen-your-team.pdf) |
| 56 | Incredible Shrinking Universe of Stocks: Causes & Consequences of Fewer U.S. Equities | 2017-03-22 | Credit Suisse | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/17-03-22-incredible-shrinking-universe-of-stocks__causes-consequences-of-fewer-u.s.-equities.pdf) |
| 57 | To Buy or Not To Buy: A Checklist for Assessing Mergers & Acquisitions | 2017-02-27 | Credit Suisse | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/17-02-27-to-buy-or-not-to-buy__a-checklist-for-assessing-mergers-acquisitions.pdf) |
| 58 | Corporate Longevity: Index Turnover and Corporate Performance | 2017-02-07 | Credit Suisse | moat | [link](https://12mv2.files.wordpress.com/2024/04/17-02-07-corporate-longevity__index-turnover-and-corporate-performance.pdf) |
| 59 | Coming Clean with Energy Cost Curves: An Interview with MIT’s Jessika Trancik | 2017-01-19 | Credit Suisse | other | [link](https://12mv2.files.wordpress.com/2024/04/17-01-19-coming-clean-with-energy-cost-curves__an-interview-with-mits-jessika-trancik.pdf) |
| 60 | Looking for Easy Games: How Passive Investing Shapes Active Management | 2017-01-04 | Credit Suisse | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/17-01-04-looking-for-easy-games__how-passive-investing-shapes-active-management.pdf) |
| 61 | Capital Allocation Outside the US: Evidence, Analytical Methods & Assessment Guidance | 2016-11-15 | Credit Suisse | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/16-11-15-capital-allocation-outside-the-us__evidence-analytical-methods-assessment-guidance.pdf) |
| 62 | Measuring the Moat: Assessing the Magnitude and Sustainability of Value Creation | 2016-11-01 | Credit Suisse | moat | [link](https://12mv2.files.wordpress.com/2024/04/16-11-01-measuring-the-moat__assessing-the-magnitude-and-sustainability-of-value-creation.pdf) |
| 63 | Capital Allocation: Evidence, Analytical Methods, and Assessment Guidance | 2016-10-19 | Credit Suisse | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/16-10-19-capital-allocation__evidence-analytical-methods-and-assessment-guidance.pdf) |
| 64 | The Base Rate Book: Integrating the Past to Better Anticipate the Future | 2016-09-26 | Credit Suisse | base rates | [link](https://12mv2.files.wordpress.com/2024/04/16-09-26-the-base-rate-book__integrating-the-past-to-better-anticipate-the-future.pdf) |
| 65 | Thirty Years: Reflections on the Ten Attributes of Great Investors | 2016-08-04 | Credit Suisse | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/16-08-04-thirty-years__reflections-on-the-ten-attributes-of-great-investors.pdf) |
| 66 | Global Industry Profit Pools: Visualizing Value Creation for an Industry | 2016-07-09 | Credit Suisse | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/16-07-09-global-industry-profit-pools__visualizing-value-creation-for-an-industry.pdf) |
| 67 | Form Follows Function: Organizational Structure and Investment Results | 2016-07-08 | Credit Suisse | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/16-07-08-form-follows-function__organizational-structure-and-investment-results.pdf) |
| 68 | Operating Leverage: A Framework for Anticipating Changes in Earnings | 2016-06-14 | Credit Suisse | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/16-06-14-operating-leverage__a-framework-for-anticipating-changes-in-earnings.pdf) |
| 69 | Thoughts on Dividends and Buybacks: Clearing Up Some Common Misconceptions | 2016-05-03 | Credit Suisse | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/16-05-03-thoughts-on-dividends-and-buybacks__clearing-up-some-common-misconceptions.pdf) |
| 70 | The Base Rate Book - Gross Profitability: Integrating the Past to Better Anticipate the Future | 2016-04-25 | Credit Suisse | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/16-04-25-the-base-rate-book-gross-profitability__integrating-the-past-to-better-anticipate-the-future.pdf) |
| 71 | What Makes for a Useful Statistic: Not All Numbers Are Created Equal | 2016-04-05 | Credit Suisse | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/16-04-05-what-makes-for-a-useful-statistic__not-all-numbers-are-created-equal.pdf) |
| 72 | The Base Rate Book - Sales Growth: Integrating the Past to Better Anticipate the Future_v2 | 2016-02-23 | Credit Suisse | base rates | [link](https://12mv2.files.wordpress.com/2024/04/16-02-23-the-base-rate-book-sales-growth__integrating-the-past-to-better-anticipate-the-future_v2.pdf) |
| 73 | Celebrating the Summit: Making an Informed Decision After a Large Price Gain | 2016-01-11 | Credit Suisse | base rates | [link](https://12mv2.files.wordpress.com/2024/04/16-01-11-celebrating-the-summit__making-an-informed-decision-after-a-large-price-gain.pdf) |
| 74 | Corporate Governance and Capital Allocation: The Governing Objective, Corporate Governance and the Two Camps | 2016-01-01 | Credit Suisse | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/16-01-01-corporate-governance-and-capital-allocation__the-governing-objective-corporate-governance-and-the-two-camps.pdf) |
| 75 | The Base Rate Book - Earnings Growth: Integrating the Past to Better Anticipate the Future | 2015-12-16 | Credit Suisse | base rates | [link](https://12mv2.files.wordpress.com/2024/04/15-12-16-the-base-rate-book-earnings-growth__integrating-the-past-to-better-anticipate-the-future.pdf) |
| 76 | What’s Going On in Your Brain? Common Investor Biases and Where They Come From | 2015-10-20 | Credit Suisse | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/15-10-20-whats-going-on-in-your-brain__common-investor-biases-and-where-they-come-from.pdf) |
| 77 | Sharpening Your Forecasting Skills: Foresight Is a Measurable Skill That You Can Cultivate | 2015-09-28 | Credit Suisse | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/15-09-28-sharpening-your-forecasting-skills__foresight-is-a-measurable-skill-that-you-can-cultivate.pdf) |
| 78 | Total Addressable Market: Methods to Estimate a Company’s Potential Sales | 2015-09-01 | Credit Suisse | expectations | [link](https://12mv2.files.wordpress.com/2024/04/15-09-01-total-addressable-market__methods-to-estimate-a-companys-potential-sales.pdf) |
| 79 | Understanding Skill: A Paradox Plus Qualitative and Quantitative Approaches | 2015-07-22 | Credit Suisse | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/15-07-22-understanding-skill__a-paradox-plus-qualitative-and-quantitative-approaches.pdf) |
| 80 | Triple Crown Teachings: Three Takeaways from the Quest for the Elusive Feat | 2015-06-04 | Credit Suisse | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/15-06-04-triple-crown-teachings__three-takeaways-from-the-quest-for-the-elusive-feat.pdf) |
| 81 | Capital Allocation - Updated: Evidence, Analytical Methods, and Assessment Guidance | 2015-06-02 | Credit Suisse | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/15-06-02-capital-allocation-updated__evidence-analytical-methods-and-assessment-guidance.pdf) |
| 82 | IQ versus RQ: Differentiating Smarts from Decision-Making Skills | 2015-05-12 | Credit Suisse | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/15-05-12-iq-versus-rq__differentiating-smarts-from-decision-making-skills.pdf) |
| 83 | The Base Rate Book - Sales Growth: Integrating the Past to Better Anticipate the Future_v1 | 2015-05-04 | Credit Suisse | base rates | [link](https://12mv2.files.wordpress.com/2024/04/15-05-04-the-base-rate-book-sales-growth__integrating-the-past-to-better-anticipate-the-future_v1.pdf) |
| 84 | Min(d)ing the Opportunity: Excess Returns Require the Chance to Apply Skill | 2015-03-17 | Credit Suisse | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/15-03-17-minding-the-opportunity__excess-returns-require-the-chance-to-apply-skill.pdf) |
| 85 | Animating Mr. Market: Adopting a Proper Psychological Attitude | 2015-02-10 | Credit Suisse | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/15-02-10-animating-mr.-market__adopting-a-proper-psychological-attitude.pdf) |
| 86 | Managing the Man Overboard Moment: Making an Informed Decision After a Large Price Drop | 2015-01-15 | Credit Suisse | base rates | [link](https://12mv2.files.wordpress.com/2024/04/15-01-15-managing-the-man-overboard-moment__making-an-informed-decision-after-a-large-price-drop.pdf) |
| 87 | Capital Allocation Outside the US: Evidence, Analytical Methods, & Assessment Guidance | 2015-01-06 | Credit Suisse | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/15-01-06-capital-allocation-outside-the-us__evidence-analytical-methods-assessment-guidance.pdf) |
| 88 | A Long Look at Short-Termism: Questioning the Premise | 2014-11-18 | Credit Suisse | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/14-11-18-a-long-look-at-short-termism__questioning-the-premise.pdf) |
| 89 | Lessons from Freestyle Chess: Merging Fundamental and Quantitative Analysis | 2014-09-10 | Credit Suisse | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/14-09-10-lessons-from-freestyle-chess__merging-fundamental-and-quantitative-analysis.pdf) |
| 90 | Capital Allocation: Evidence, Analytical Methods, and Assessment Guidance | 2014-08-05 | Credit Suisse | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/14-08-05-capital-allocation__evidence-analytical-methods-and-assessment-guidance.pdf) |
| 91 | Calculating Return on Invested Capital: How to Determine ROIC and Address Common Issues | 2014-06-04 | Credit Suisse | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/14-06-04-calculating-return-on-invested-capital__how-to-determine-roic-and-address-common-issues.pdf) |
| 92 | Disbursing Cash to Shareholders: FAQ's about Buybacks and Dividends | 2014-05-06 | Credit Suisse | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/14-05-06-disbursing-cash-to-shareholders__faqs-about-buybacks-and-dividends.pdf) |
| 93 | Why Corporate Longevity Matters: What Index Turnover Tells Us about Corporate Results | 2014-04-16 | Credit Suisse | moat | [link](https://12mv2.files.wordpress.com/2024/04/14-04-16-why-corporate-longevity-matters__what-index-turnover-tells-us-about-corporate-results.pdf) |
| 94 | Methods to Improve Decisions: Five Common Mistakes and How to Address Them | 2014-02-24 | Credit Suisse | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/14-02-24-methods-to-improve-decisions__five-common-mistakes-and-how-to-address-them.pdf) |
| 95 | What Does a Price-Earnings Multiple Mean? An Analytical Bridge between P/Es and Solid Economics | 2014-01-29 | Credit Suisse | expectations | [link](https://12mv2.files.wordpress.com/2024/04/14-01-29-what-does-a-price-earnings-multiple-mean__an-analytical-bridge-between-p-es-and-solid-economics.pdf) |
| 96 | Building an Effective Team: How to Manage a Team to Make Good Decisions | 2014-01-08 | Credit Suisse | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/14-01-08-building-an-effective-team__how-to-manage-a-team-to-make-good-decisions.pdf) |
| 97 | Economic Returns, Reversion to the Mean, and Total Shareholder Returns: Anticipating Change Is Hard but Profitable | 2013-12-06 | Credit Suisse | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/13-12-06-economic-returns-reversion-to-the-mean-and-total-shareholder-returns__anticipating-change-is-hard-but-profitable.pdf) |
| 98 | Outcome Bias and the Interpreter: How Our Minds Confuse Skill and Luck | 2013-10-15 | Credit Suisse | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/13-10-15-outcome-bias-and-the-interpreter__how-our-minds-confuse-skill-and-luck.pdf) |
| 99 | Estimating the Cost of Capital: A Practical Guide to Assessing Opportunity Cost | 2013-10-08 | Credit Suisse | expectations | [link](https://12mv2.files.wordpress.com/2024/04/13-10-08-estimating-the-cost-of-capital__a-practical-guide-to-assessing-opportunity-cost.pdf) |
| 100 | How to Model Reversion to the Mean: Determining How Fast, and to What Mean, Results Revert | 2013-09-17 | Credit Suisse | base rates | [link](https://12mv2.files.wordpress.com/2024/04/13-09-17-how-to-model-reversion-to-the-mean__determing-how-fast-and-to-what-mean-results-revert.pdf) |
| 101 | Measuring the Moat: Assessing the Magnitude and Sustainability of Value Creation | 2013-07-22 | Credit Suisse | moat | [link](https://12mv2.files.wordpress.com/2024/04/13-07-22-measuring-the-moat__assessing-the-magnitude-and-sustainability-of-value-creation.pdf) |
| 102 | Alpha and the Paradox of Skill: Results Reflect Your Skill and the Game You Are Playing | 2013-07-15 | Credit Suisse | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/13-07-15-alpha-and-the-paradox-of-skill__results-reflect-your-skill-and-the-game-you-are-playing.pdf) |
| 103 | Cultivating Your Judgment Skills: A Framework for Improving the Quality of Decisions | 2013-05-07 | Credit Suisse | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/13-05-07-cultivating-your-judgment-skills__a-framework-for-improving-the-quality-of-decisions.pdf) |
| 104 | The Importance of Expectations: The Question that Bears Repeating: What’s Priced in? | 2012-08-21 | Legg Mason | expectations | [link](https://12mv2.files.wordpress.com/2024/04/12-08-21-the-importance-of-expectations__the-question-that-bears-repeating__whats-priced-in.pdf) |
| 105 | Share Repurchase from All Angles: Assessing Buybacks, No Matter Where You Sit | 2012-06-11 | Legg Mason | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/12-06-11-share-repurchase-from-all-angles__assessing-buybacks-no-matter-where-you-sit.pdf) |
| 106 | Seeking Portfolio Manager Skill: Active Share and Tracking Error as a Means to Anticipate Alpha | 2012-02-24 | Legg Mason | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/12-02-24-seeking-portfolio-manager-skill__active-share-and-tracking-error-as-a-means-to-anticipate-alpha.pdf) |
| 107 | The Coffee Can Approach: Why Doing Less Can Leave You with More | 2011-03-25 | Legg Mason | expectations | [link](https://12mv2.files.wordpress.com/2024/04/11-03-25-the-coffee-can-approach__why-doing-less-can-leave-you-with-more.pdf) |
| 108 | Blaming the Rat: Incentives, Motivation, and How They Interact | 2011-01-12 | Legg Mason | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/11-01-12-blaming-the-rat__incentives-motivation-and-how-they-interact.pdf) |
| 109 | Untangling Skill and Luck: How to Think About Outcomes - Past, Present, and Future | 2010-07-15 | Legg Mason | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/10-07-15-untangling-skill-and-luck__how-to-think-about-outcomes-past-present-and-future.pdf) |
| 110 | It's All about Managing for Value | 2010-06-11 | Legg Mason | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/10-06-11-its-all-about-managing-for-value.pdf) |
| 111 | The Colonel Blotto Game: Transitivity and How to Win When You’re an Underdog | 2010-05-05 | Legg Mason | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/10-05-05-the-colonel-blotto-game__transitivity-and-how-to-win-when-youre-an-underdog.pdf) |
| 112 | Surge in the Urge to Merge: M&A: Trends and Analysis | 2010-01-12 | Legg Mason | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/10-01-12-surge-in-the-urge-to-merge__ma__trends-and-analysis.pdf) |
| 113 | Long-Term Investing: How I Learned to Stop Worrying and Ignore Volatility | 2008-12-15 | Legg Mason | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/08-12-15-long-term-investing__how-i-learned-to-stop-worrying-and-ignore-volatility.pdf) |
| 114 | ROIC Patterns and Shareholder Returns: Sorting Fundamentals and Expectations | 2008-01-18 | Legg Mason | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/08-01-18-roic-patterns-and-shareholder-returns__sorting-fundamentals-and-expectations.pdf) |
| 115 | Fat Tails and Nonlinearity: Diversity Breakdowns and Invisible Vulnerability | 2007-12-20 | Legg Mason | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/07-12-20-fat-tails-and-nonlinearity__diversity-breakdowns-and-invisible-vulnerability.pdf) |
| 116 | Death, Taxes, and Reversion to the Mean: ROIC Patterns: Luck, Persistence, and What to Do About It | 2007-12-14 | Legg Mason | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/07-12-14-death-taxes-and-reversion-to-the-mean__roic-patterns__luck-persistence-and-what-to-do-about-it.pdf) |
| 117 | Was Harry Potter Inevitable? Cumulative Advantage, Counterfactuals, and the Halo Effect | 2007-09-07 | Legg Mason | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/07-09-07-was-harry-potter-inevitable__cumulative-advantage-counterfactuals-and-the-halo-effect.pdf) |
| 118 | Turtles in Omaha: The Mindset of Great Investors | 2007-05-23 | Legg Mason | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/07-05-23-turtles-in-omaha__the-mindset-of-great-investors.pdf) |
| 119 | Explaining the Wisdom of Crowds: Applying the Logic of Diversity | 2007-03-20 | Legg Mason | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/07-03-20-explaining-the-wisdom-of-crowds__applying-the-logic-of-diversity.pdf) |
| 120 | Importance of Diverse Thinking: Why the Santa Fe Institute Can Make You a Better Investor | 2007-01-16 | Legg Mason | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/07-01-16-importance-of-diverse-thinking__why-the-santa-fe-institute-can-make-you-a-better-investor.pdf) |
| 121 | Interdisciplinary Perspectives on Risk | 2006-08-15 | Legg Mason | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/06-08-15-interdisciplinary-perspectives-on-risk.pdf) |
| 122 | Long-Term Investing in a Short-Term World: How Psychology and Incentives Shape the Investment Industry | 2006-05-18 | Legg Mason | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/06-05-18-long-term-investing-in-a-short-term-world__how-psychology-and-incentives-shape-the-investment-industry.pdf) |
| 123 | Common Errors in DCF Models: Do You Use Economically Sound & Transparent Models? | 2006-03-16 | Legg Mason | expectations | [link](https://12mv2.files.wordpress.com/2024/04/06-03-16-common-errors-in-dcf-models__do-you-use-economically-sound-transparent-models.pdf) |
| 124 | Size Matters: The Kelly Criterion and the Importance of Money Management | 2006-02-01 | Legg Mason | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/06-02-01-size-matters__the-kelly-criterion-and-the-importance-of-money-management.pdf) |
| 125 | Clear Thinking about Share Repurchase: Capital Allocation, Dividends & Share Repurchase | 2006-01-10 | Legg Mason | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/06-01-10-clear-thinking-about-share-repurchase__capital-allocation-dividends-share-repurchase.pdf) |
| 126 | Are You an Expert? Experts and Markets | 2005-10-28 | Legg Mason | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/05-10-28-are-you-an-expert-experts-and-markets.pdf) |
| 127 | Aver and Aversion: What Two Recent Experiments Mean for Investors | 2005-08-09 | Legg Mason | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/05-08-09-aver-and-aversion__what-two-recent-experiments-mean-for-investors.pdf) |
| 128 | The Ecosystem Edge | 2005-07-27 | Legg Mason | moat | [link](https://12mv2.files.wordpress.com/2024/04/05-07-27-the-ecosystem-edge.pdf) |
| 129 | Capital Ideas Revisited - Part 2: Thoughts on Beating a Mostly-Efficient Stock Market | 2005-05-20 | Legg Mason | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/05-05-20-capital-ideas-revisited-part-2__thoughts-on-beating-a-mostly-efficient-stock-market.pdf) |
| 130 | Capital Ideas Revisited: The Prime Directive, Sharks, and The Wisdom of Crowds | 2005-03-30 | Legg Mason | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/05-03-30-capital-ideas-revisited__the-prime-directive-sharks-and-the-wisdom-of-crowds.pdf) |
| 131 | Contrarian Investing: The Psychology of Going Against the Crowd | 2005-03-08 | Legg Mason | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/05-03-08-contrarian-investing__the-psychology-of-going-against-the-crowd.pdf) |
| 132 | M&M on Valuation | 2005-01-14 | Legg Mason | expectations | [link](https://12mv2.files.wordpress.com/2024/04/05-01-14-mm-on-valuation.pdf) |
| 133 | The Economics of Customer Businesses | 2004-12-09 | Legg Mason | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/04-12-09-the-economics-of-customer-businesses.pdf) |
| 134 | Exploring Network Economics | 2004-10-11 | Legg Mason | moat | [link](https://12mv2.files.wordpress.com/2024/04/04-10-11-exploring-network-economics.pdf) |
| 135 | Employee Stock Options: Theory and Practice | 2004-09-07 | Legg Mason | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/04-09-07-employee-stock-options__theory-and-practice.pdf) |
| 136 | The Life of Game: Sports, Stats, and the Lessons they Teach Us | 2004-08-05 | Legg Mason | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/04-08-05-the-life-of-game__sports-stats-and-the-lessons-they-teach-us.pdf) |
| 137 | Decision-Making for Investors: Theory, Practice, and Pitfalls | 2004-05-24 | Legg Mason | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/04-05-24-decision-making-for-investors__theory-practice-and-pitfalls.pdf) |
| 138 | I’ve Fallen and I Can’t Get Up: Mean Reversion and Turnarounds | 2004-02-10 | Credit Suisse First Boston | base rates | [link](https://12mv2.files.wordpress.com/2024/04/04-02-10-ive-fallen-and-i-cant-get-up__mean-reversion-and-turnarounds.pdf) |
| 139 | Mine Your Mind: Neuroscience and Investing | 2003-11-04 | Credit Suisse First Boston | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/03-11-04-mine-your-mind__neuroscience-and-investing.pdf) |
| 140 | The Pyramid of Numbers: Firm Size, Growth Rates, and Valuation | 2003-09-23 | Credit Suisse First Boston | expectations | [link](https://12mv2.files.wordpress.com/2024/04/03-09-23-the-pyramid-of-numbers__firm-size-growth-rates-and-valuation.pdf) |
| 141 | All I Really Need to Know I Learned at a Tupperware Party: What Tupperware Parties Teach You about Investing and Life | 2003-02-25 | Credit Suisse First Boston | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/03-02-25-all-i-really-need-to-know-i-learned-at-a-tupperware-party__what-tupperware-parties-teach-you-about-investing-and-life.pdf) |
| 142 | Integrating the Outliers: Two Lessons from the St. Petersburg Paradox | 2003-01-28 | Credit Suisse First Boston | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/03-01-28-integrating-the-outliers__two-lessons-from-the-st.-petersburg-paradox.pdf) |
| 143 | Measuring the Moat: Assessing the Magnitude and Sustainability of Value Creation | 2002-12-16 | Credit Suisse First Boston | moat | [link](https://12mv2.files.wordpress.com/2024/04/02-12-16-measuring-the-moat__assessing-the-magnitude-and-sustainability-of-value-creation.pdf) |
| 144 | The Janitor’s Dream: Why Listening to Individuals Can be Hazardous to Your Wealth | 2002-06-18 | Credit Suisse First Boston | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/02-06-18-the-janitors-dream__why-listening-to-individuals-can-be-hazardous-to-your-wealth.pdf) |
| 145 | Great (Growth) Expectations: On the Limits of Corporate Growth | 2002-04-23 | Credit Suisse First Boston | expectations | [link](https://12mv2.files.wordpress.com/2024/04/02-04-23-great-growth-expectations__on-the-limits-of-corporate-growth.pdf) |
| 146 | A Tail of Two Worlds: Fat Tails and Investing | 2002-04-09 | Credit Suisse First Boston | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/02-04-09-a-tail-of-two-worlds__fat-tails-and-investing.pdf) |
| 147 | A Process for Outperformance: Thoughts on Organizing for Investing Success | 2002-03-26 | Credit Suisse First Boston | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/02-03-26-a-process-for-outperformance__thoughts-on-organizing-for-investing-success.pdf) |
| 148 | The Babe Ruth Effect: Frequency versus Magnitude | 2002-01-29 | Credit Suisse First Boston | skill/luck | [link](https://12mv2.files.wordpress.com/2024/04/02-01-29-the-babe-ruth-effect__frequency-versus-magnitude.pdf) |
| 149 | Ruminations on Risk: Beta Versus Margin of Safety | 2001-08-03 | Credit Suisse First Boston | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/01-08-03-ruminations-on-risk__beta-versus-margin-of-safety.pdf) |
| 150 | Diffusion Confusion: The Rising Role of the Replacement Cycle | 2001-08-01 | Credit Suisse First Boston | moat | [link](https://12mv2.files.wordpress.com/2024/04/01-08-01-diffusion-confusion__the-rising-role-of-the-replacement-cycle.pdf) |
| 151 | Where’s the Bar? Introducing Market-Expected Return on Investment (MEROI) | 2001-06-12 | Credit Suisse First Boston | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/01-06-12-wheres-the-bar-introducing-market-expected-return-on-investment-meroi.pdf) |
| 152 | Thoughts On Valuation II: An Epistemological View | 2001-05-31 | Credit Suisse First Boston | expectations | [link](https://12mv2.files.wordpress.com/2024/04/01-05-31-thoughts-on-valuation-ii__an-epistemological-view.pdf) |
| 153 | Fill and Kill: Succeeding with Survivors is Nothing New | 2001-04-05 | Credit Suisse First Boston | other | [link](https://12mv2.files.wordpress.com/2024/04/01-04-05-fill-and-kill__succeeding-with-survivors-is-nothing-new.pdf) |
| 154 | Nasdaq Blues and Clues - Part II: Expectations Analysis for the Nasdaq 100 | 2001-03-05 | Credit Suisse First Boston | expectations | [link](https://12mv2.files.wordpress.com/2024/04/01-03-05-nasdaq-blues-and-clues-part-ii__expectations-analysis-for-the-nasdaq-100.pdf) |
| 155 | Wanna Be GE: Creating Value Through Business Category Evolution | 2001-02-14 | Credit Suisse First Boston | moat | [link](https://12mv2.com/wp-content/uploads/2024/06/01-02-14-wanna-be-ge__creating-value-through-business-category-evolution.pdf) |
| 156 | Innovation and Markets: How Innovation Affects the Investing Process | 2000-12-12 | Credit Suisse First Boston | other | [link](https://12mv2.files.wordpress.com/2024/04/00-12-12-innovation-and-markets__how-innovation-affects-the-investing-process.pdf) |
| 157 | Nasdaq Blues and Clues: Expectations Analysis for the Nasdaq 100 | 2000-12-01 | Credit Suisse First Boston | expectations | [link](https://12mv2.com/wp-content/uploads/2024/06/00-12-01-nasdaq-blues-and-clues__expectations-analysis-for-the-nasdaq-100.pdf) |
| 158 | It's the Ecology, Stupid: How Breakdowns in Market Diversity Can Lead to Volatility | 2000-09-11 | Credit Suisse First Boston | market efficiency | [link](https://12mv2.com/wp-content/uploads/2024/06/00-09-11-its-the-ecology-stupid__how-breakdowns-in-market-diversity-can-lead-to-volatility.pdf) |
| 159 | Still Powerful: The Internet’s Hidden Order | 2000-07-07 | Credit Suisse First Boston | moat | [link](https://12mv2.files.wordpress.com/2024/04/00-07-07-still-powerful__the-internets-hidden-order.pdf) |
| 160 | Network to Net Worth: Exploring Network Dynamics | 2000-05-11 | Credit Suisse First Boston | moat | [link](https://12mv2.com/wp-content/uploads/2024/06/00-05-11-network-to-net-worth__exploring-network-dynamics.pdf) |
| 161 | Counting What Counts: Cash Flow as a Universal Language | 2000-02-04 | Credit Suisse First Boston | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/00-02-04-counting-what-counts__cash-flow-as-a-universal-language.pdf) |
| 162 | Absolute Power: The Internet’s Hidden Order | 1999-12-21 | Credit Suisse First Boston | moat | [link](https://12mv2.files.wordpress.com/2024/04/99-12-21-absolute-power__the-internets-hidden-order.pdf) |
| 163 | The Triumph of Bits: Mental Models for Successful Investment | 1999-12-10 | Credit Suisse First Boston | moat | [link](https://12mv2.files.wordpress.com/2024/04/99-12-10-the-triumph-of-bits__mental-models-for-successful-investment.pdf) |
| 164 | Atoms, Bits, and Cash: The ABCs of Investing in the New Economy | 1999-11-22 | Credit Suisse First Boston | moat | [link](https://12mv2.files.wordpress.com/2024/04/99-11-22-atoms-bits-and-cash__the-abcs-of-investing-in-the-new-economy.pdf) |
| 165 | The Retailer's Dilemma: Revenge of the Nerds: How the New Value Network Challenges Incumbents | 1999-10-25 | Credit Suisse First Boston | moat | [link](https://12mv2.com/wp-content/uploads/2024/06/99-10-25-the-retailers-dilemma__revenge-of-the-nerds__how-the-new-value-network-challenges-incumbents.pdf) |
| 166 | Get Real: Using Real Options in Security Analysis | 1999-06-23 | Credit Suisse First Boston | expectations | [link](https://12mv2.files.wordpress.com/2024/04/99-06-23-get-real__using-real-options-in-security-analysis.pdf) |
| 167 | Value Explosion: Exploring Barriers to Entry for Internet Companies | 1999-03-11 | Credit Suisse First Boston | moat | [link](https://12mv2.com/wp-content/uploads/2024/06/99-03-11-value-explosion__exploring-barriers-to-entry-for-internet-companies.pdf) |
| 168 | Cash Flow.com: Cash Economics in the New Economy | 1999-02-26 | Credit Suisse First Boston | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/99-02-26-cash-flow.com__cash-economics-in-the-new-economy.pdf) |
| 169 | The (Fat) Tail that Wags the Dog: Demystifying the Stock Market’s Performance | 1999-02-04 | Credit Suisse First Boston | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/99-02-04-the-fat-tail-that-wags-the-dog-demystifying-the-stock-markets-performance.pdf) |
| 170 | Rational Exuberance? Is There Method behind the Madness in Internet Stock Valuations? | 1999-01-26 | Credit Suisse First Boston | expectations | [link](https://12mv2.files.wordpress.com/2024/04/99-01-26-rational-exuberance-is-there-method-behind-the-madness-in-internet-stock-valuations.pdf) |
| 171 | The Invisible Lead Steer: New Answers to Old Questions About the Stock Market | 1998-12-10 | Credit Suisse First Boston | expectations | [link](https://12mv2.files.wordpress.com/2024/04/98-12-10-the-invisible-lead-steer__new-answers-to-old-questions-about-the-stock-market.pdf) |
| 172 | On The Shoulders of Giants: Mental Models for the New Millenium | 1998-11-16 | Credit Suisse First Boston | other | [link](https://12mv2.files.wordpress.com/2024/04/98-11-16-on-the-shoulders-of-giants__mental-models-for-the-new-millenium.pdf) |
| 173 | A Piece of the Action: Employee Stock Options in the New Economy | 1998-11-02 | Credit Suisse First Boston | ROIC | [link](https://12mv2.files.wordpress.com/2024/04/98-11-02-a-piece-of-the-action__employee-stock-options-in-the-new-economy.pdf) |
| 174 | Why Strategy Matters: Exploring the link between strategy, competitive advantage and the stock market | 1998-09-29 | Credit Suisse First Boston | moat | [link](https://12mv2.com/wp-content/uploads/2024/06/98-09-29-why-strategy-matters__exploring-the-link-between-strategy-competitive-advantage-and-the-stock-market.pdf) |
| 175 | To Buy or Not to Buy: Issues and Considerations Surrounding Share Repurchase | 1998-08-07 | Credit Suisse First Boston | capital allocation | [link](https://12mv2.com/wp-content/uploads/2024/06/98-08-07-to-buy-or-not-to-buy__issues-and-considerations-surrounding-share-repurchase.pdf) |
| 176 | Let’s Make a Deal: A Practical Framework for Assessing M&A Activity | 1998-04-27 | Credit Suisse First Boston | capital allocation | [link](https://12mv2.files.wordpress.com/2024/04/98-04-27-lets-make-a-deal__a-practical-framework-for-assessing-ma-activity.pdf) |
| 177 | Thoughts on Valuation | 1997-10-21 | Credit Suisse First Boston | expectations | [link](https://12mv2.files.wordpress.com/2024/04/97-10-21-thoughts-on-valuation.pdf) |
| 178 | Shift Happens: On a New Paradigm of the Markets as a Complex Adaptive System | 1997-10-21 | Credit Suisse First Boston | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/97-10-21-shift-happens__on-a-new-paradigm-of-the-markets-as-a-complex-adaptive-system.pdf) |
| 179 | What Have You Learned in the Past 2 Seconds? | 1997-03-12 | Credit Suisse First Boston | decision-making | [link](https://12mv2.files.wordpress.com/2024/04/97-03-12-what-have-you-learned-in-the-past-2-seconds.pdf) |
| 180 | Competitive Advantage Period “CAP” - The Neglected Value Driver | 1997-01-14 | Credit Suisse First Boston | moat | [link](https://12mv2.files.wordpress.com/2024/04/97-01-14-competitive-advantage-period-cap-the-neglected-value-drive-1.pdf) |
| 181 | Plus Ça Change, Plus C’est Pareil: The More Things Change, the More They Stay the Same | 1995-12-13 | Credit Suisse First Boston | market efficiency | [link](https://12mv2.files.wordpress.com/2024/04/95-12-13-plus-ca-change-plus-cest-pareil-the-more-things-change-the-more-they-stay-the-same.pdf) |

## Other written pieces (articles, journal papers, book excerpts, interviews, talks): 52 items

| Title | Year | Form | URL |
|---|---|---|---|
| Sean Delaney Interview | 2020 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/20-07-21-sean-delaney-interview.pdf) |
| MOI Global Interview | 2019 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/19-09-19-moi-global-interview.pdf) |
| Capital Allocators Podcast Interview | 2019 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/19-05-13-capital-allocators-podcast-interview.pdf) |
| Graham & Doddsville Interview (Issue 33) | 2018 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/18-10-12-graham-doddsville-interview-issue-33.pdf) |
| Motley Fool Interview | 2016 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/16-10-18-motley-fool-interview.pdf) |
| 2016 Thought Leader Forum: What Being Wrong Can Teach You About Being Right | 2016 | Forum Talk | [link](https://12mv2.files.wordpress.com/2024/04/16-05-19-2016-thought-leader-forum__what-being-wrong-can-teach-you-about-being-right.pdf) |
| 2015 Thought Leader Forum: Attention - Pay Now or Pay Later | 2015 | Forum Talk | [link](https://12mv2.files.wordpress.com/2024/04/15-06-25-2015-thought-leader-forum__attention-pay-now-or-pay-later.pdf) |
| Intuition Is Vastly Overrated | 2015 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/15-06-11-intuition-is-vastly-overrated.pdf) |
| Farnam Street: In Conversation with Daniel Kahneman | 2015 | Interviewer | [link](https://12mv2.files.wordpress.com/2024/04/15-01-30-farnam-street__in-conversation-with-daniel-kahneman.pdf) |
| First Post Interview | 2014 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/14-12-20-first-post-interview.pdf) |
| 2014 Thought Leader Forum: Art and Science of Prediction | 2014 | Forum Talk | [link](https://12mv2.files.wordpress.com/2024/04/14-06-10-2014-thought-leader-forum__art-and-science-of-prediction.pdf) |
| The Rise of Business Networks | 2014 | Powerpoint | [link](https://12mv2.files.wordpress.com/2024/04/14-06-01-the-rise-of-business-networks.pdf) |
| A Discussion of Corporate Investment and Payout Policy | 2014 | Journal | [link](https://12mv2.files.wordpress.com/2024/04/14-05-28-a-discussion-of-corporate-investment-and-payout-policy.pdf) |
| Farnam Street Interview No. 4 | 2013 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/13-08-01-farnam-street-interview-no.-4.pdf) |
| Understanding the Role of Luck in Our Lives | 2013 | Article | [link](https://12mv2.files.wordpress.com/2024/04/13-01-31-understanding-the-role-of-luck-in-our-lives.pdf) |
| Luck and Skill Untangled: The Science of Success | 2012 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/12-11-16-luck-and-skill-untangled__the-science-of-success.pdf) |
| The Paradox of Skill: Why Greater Skill Leads to More Luck | 2012 | Powerpoint | [link](https://12mv2.files.wordpress.com/2024/04/12-11-14-the-paradox-of-skill__why-greater-skill-leads-to-more-luck.pdf) |
| When Investing - What Matters More Skills or Luck? | 2012 | Article | [link](https://12mv2.files.wordpress.com/2024/04/12-11-12-when-investing-what-matters-more-skills-or-luck.pdf) |
| Is Asset Management Just a Glorified Lottery? | 2012 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/12-11-01-is-asset-management-just-a-glorified-lottery.pdf) |
| The Success Equation - Introduction (The Sources of Success) | 2012 | Book Excerpt | [link](https://12mv2.files.wordpress.com/2024/04/12-10-16-the-success-equation-introduction-the-sources-of-success.pdf) |
| The True Measures Of Success: Most companies use the wrong performance metrics. Don’t be one of them. | 2012 | Magazine | [link](https://12mv2.files.wordpress.com/2024/04/12-09-27-the-true-measures-of-success__most-companies-use-the-wrong-performance-metrics.-dont-be-one-of-them.pdf) |
| The Facts of Luck | 2012 | Article | [link](https://12mv2.files.wordpress.com/2024/04/12-06-11-the-facts-of-luck.pdf) |
| DNA Interview | 2012 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/12-06-04-dna-interview.pdf) |
| Embracing Complexity | 2011 | Magazine | [link](https://12mv2.files.wordpress.com/2024/04/11-09-15-embracing-complexity.pdf) |
| Steve Forbes Interview | 2011 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/11-07-11-steve-forbes-interview.pdf) |
| Martin Kronicle Interview | 2010 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/10-05-04-martin-kronicle-interview.pdf) |
| Emerald Group Interview | 2010 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/10-03-01-emerald-group-interview.pdf) |
| PBS Interview | 2010 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/10-02-15-pbs-interview.pdf) |
| Asian Investor Interview | 2009 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/09-11-23-asian-investor-interview.pdf) |
| Research 2.0 Interview | 2009 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/09-11-09-research-2.0-interview.pdf) |
| Time Interview | 2009 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/09-09-29-time-interview.pdf) |
| SimoleonSense.com Interview | 2009 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/09-09-28-simoleonsense.com-interview.pdf) |
| Think Twice - Ch. 1 (The Outside View: Why Big Brown Was a Bad Bet) | 2009 | Preview Chapter | [link](https://12mv2.files.wordpress.com/2024/04/09-03-11-think-twice-ch.-1-the-outside-view__why-big-brown-was-a-bad-bet.pdf) |
| Graham & Doddsville Interview (Issue 5) | 2009 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/09-02-14-graham-doddsville-interview-issue-5.pdf) |
| Decision Making for Investors | 2008 | Powerpoint | [link](https://12mv2.files.wordpress.com/2024/04/08-10-15-decision-making-for-investors.pdf) |
| The Sociology of Markets | 2008 | Book Excerpt | [link](https://12mv2.files.wordpress.com/2024/04/08-06-12-the-sociology-of-markets.pdf) |
| The Wisdom and Whims of the Collective | 2007 | Magazine | [link](https://12mv2.files.wordpress.com/2024/04/07-12-07-the-wisdom-and-whims-of-the-collective.pdf) |
| Anatomy Of A Market Crash | 2007 | Article | [link](https://12mv2.files.wordpress.com/2024/04/07-10-25-anatomy-of-a-market-crash.pdf) |
| Getting Out of Embed: The Role of Social Context in Decision Making | 2006 | Powerpoint | [link](https://12mv2.files.wordpress.com/2024/04/06-08-03-getting-out-of-embed__the-role-of-social-context-in-decision-making.pdf) |
| Columbia University Press Interview | 2006 | Interview | [link](https://12mv2.files.wordpress.com/2024/04/06-08-01-columbia-university-press-interview.pdf) |
| Expectations Investing: Taking Advantage of a Short-Term World | 2006 | Powerpoint | [link](https://12mv2.files.wordpress.com/2024/04/06-06-06-expectations-investing__taking-advantage-of-a-short-term-world.pdf) |
| More Than You Know - Ch. 1 (Be the House: Process and Outcome in Investing) | 2006 | Preview Chapter | [link](https://12mv2.files.wordpress.com/2024/04/06-04-21-more-than-you-know-ch.-1-be-the-house__process-and-outcome-in-investing.pdf) |
| Expectations Investing: Reading Stock Prices for Better Returns | 2005 | Powerpoint | [link](https://12mv2.files.wordpress.com/2024/04/05-12-01-expectations-investing__reading-stock-prices-for-better-returns.pdf) |
| Attributes of a Good Investment Process: The Critical Role of Decision Making | 2005 | Powerpoint | [link](https://12mv2.files.wordpress.com/2024/04/05-09-28-attributes-of-a-good-investment-process__the-critical-role-of-decision-making.pdf) |
| Revisiting Market Efficiency: The Stock Market as a Complex Adaptive System | 2005 | Journal | [link](https://12mv2.files.wordpress.com/2024/04/05-04-11-revisiting-market-efficiency__the-stock-market-as-a-complex-adaptive-system.pdf) |
| How The Market “Gets It”: Why It’s So Hard to Beat the Market | 2003 | Powerpoint | [link](https://12mv2.files.wordpress.com/2024/04/03-03-05-how-the-market-gets-it__why-its-so-hard-to-beat-the-market.pdf) |
| Valuation: An Epistemological View | 2002 | Journal | [link](https://12mv2.files.wordpress.com/2024/04/02-05-01-valuation__an-epistemological-view.pdf) |
| The New Economy: Mental Models for Market Outperformance | 2001 | Powerpoint | [link](https://12mv2.files.wordpress.com/2024/04/01-03-03-the-new-economy__mental-models-for-market-outperformance.pdf) |
| Does It Pay to Be an Active Investor | 2001 | Bonus Chapter | [link](https://12mv2.files.wordpress.com/2024/04/01-03-01-does-it-pay-to-be-an-active-investor.pdf) |
| Pitfalls to Avoid | 2001 | Bonus Chapter | [link](https://12mv2.files.wordpress.com/2024/04/01-02-01-pitfalls-to-avoid.pdf) |
| The Trouble with Earnings and Price/Earnings Multiples | 2001 | Bonus Chapter | [link](https://12mv2.files.wordpress.com/2024/04/01-01-01-the-trouble-with-earnings-and-price-earnings-multiples.pdf) |
| Columbia Business School: Security Analysis - Student Lecture Notes | 2000 | Class Notes | [link](https://12mv2.files.wordpress.com/2024/04/00-08-01-columbia-business-school__security-analysis-student-lecture-notes.pdf) |

## Audio/video

The official archive also lists 52 videos and 32 podcasts/audio episodes (Capital Allocators, Masters in Business, Acquired, Tim Ferriss, Norges Bank and others, plus his own Value Investing with Legends interviews). Browse them at https://www.michaelmauboussin.com/ (Writing / archive section).
