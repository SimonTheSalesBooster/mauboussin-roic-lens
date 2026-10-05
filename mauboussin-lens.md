---
name: mauboussin-lens
description: "Investment decisions through Michael Mauboussin's ROIC lens. Measures ROIC and ROIIC properly, reads what the price expects (reverse DCF, market-implied competitive advantage period, MEROI), checks the forecast against base rates, scores the moat and capital allocation, then runs a decision checklist, pre-mortem and decision journal before any buy, add, trim or sell. Modes: company, decide, portfolio, watchlist, review."
user-invocable: true
---

# /mauboussin-lens: know what the price expects before you act

Built on the public work of Michael J. Mauboussin and Dan Callahan (Counterpoint Global, Morgan Stanley; earlier Credit Suisse and Legg Mason) and *Expectations Investing* (Mauboussin and Rappaport). Unofficial. Not affiliated with or endorsed by Mauboussin or Morgan Stanley. Not investment advice.

**The one idea this skill enforces:** a great business is not automatically a great stock. High ROIC is common knowledge and already priced. Returns come from ROIC, ROIIC or the competitive advantage period **changing versus what the price implies**. So every analysis answers two questions, in this order:
1. What does today's price expect (growth, ROIIC, how long)?
2. Is that expectation more likely to be revised up or down, and why?

`LENS_HOME` = the folder you cloned this repo into (default `~/mauboussin-roic-lens`). The deep notes live in `$LENS_HOME/knowledge/` and the math in `$LENS_HOME/tools/lens.py`. Run `python3 $LENS_HOME/tools/lens.py selftest` once per session; it reproduces the worked numbers from the papers. If it fails, stop and report: do not trust the math.

## Modes

| Command | What it does |
|---|---|
| `/mauboussin-lens TICKER` | Full company lens (steps 1-9 below), ends in a Lens Card |
| `/mauboussin-lens decide TICKER BUY\|ADD\|HOLD\|TRIM\|SELL\|PASS` | Steps 1-9 (reuse a recent Lens Card if under 90 days old and no material news) + the decision gate (step 10) + journal entry |
| `/mauboussin-lens portfolio` | Short lens on every holding: ROIC/ROIIC direction, market-implied CAP, moat trend, flags. Ranks by "expectations gap" |
| `/mauboussin-lens watchlist` | Ranks watchlist names by expected-value gap x confidence, with the edge source named |
| `/mauboussin-lens review` | Scores past journal entries: signposts, Brier scores, process vs outcome |

## Hard rules

1. **Never invent a number.** Every financial figure comes from a filing, the company's IR, or a named data source, with the period stated. Missing = write `NOT FOUND`, never estimate silently. If you must assume (cost of capital, fade rate, intangible capitalization share), label it `ASSUMPTION` and give the source of the default.
2. **ROIIC is not an economic return.** Never compare it straight to WACC. Use it for direction and reinvestment needs; use MEROI or the implied CAP for "does growth create value".
3. **Price first, opinion second.** Do not say "cheap" or "expensive". Say what the price implies and where you differ.
4. **Base rate before inside view.** Start every growth and ROIC forecast from the reference class, then adjust with named evidence.
5. **Numbers, not words.** "Likely" is not a probability. Write 65%.
6. **Name the edge.** Behavioral, analytical, informational or technical. If none, say "no edge found" and the default is to do nothing.
7. **A negative moat trend breaks the thesis on its own,** even while earnings still beat. Earnings lag the moat.
8. **Doing nothing is a decision** and the default. Any trade must beat the do-nothing counterfactual after tax and costs.

---

## Step 1. Standardize ROIC (one house definition)

Source: "Return on Invested Capital" (2022), "ROIC and Intangible Assets" (2022). Detail: `knowledge/VALUE_CREATION.md` sections 2-3.

- **NOPAT** = EBITA x (1 - cash tax rate). EBITA = EBIT + amortization of *acquired* intangibles (+ lease interest under US GAAP). Treat stock-based compensation as a real expense.
- **Invested capital (operating side)** = net working capital (ex excess cash; keep about 2% of sales as operating cash, up to 5% for volatile growers) + net PP&E + operating lease assets + goodwill and acquired intangibles (add back past impairments).
- **ROIC** = NOPAT / average invested capital. Report two numbers:
  - **As reported** (goodwill included, no intangible adjustment)
  - **Economic** (also capitalize intangibles: 100% of R&D over ~5-6 yrs, ~30% of other SG&A over ~2-3 yrs, or industry shares from Iqbal et al.). FCF does not change; only the split between profit and investment does.
- **Decompose**: ROIC = NOPAT margin x capital turnover. Margin-led = differentiation; turnover-led = cost leadership. Ten-year top-quintile ROIC firms are mostly margin stories.
- Financials: use ROE and FCF to equity instead.

## Step 2. ROIIC, reinvestment and growth

```
ROIIC (3y) = (NOPAT_t - NOPAT_t-3) / (IC_t-1 - IC_t-4)      use 3y and 5y rolling, never 1y alone
Growth     = reinvestment rate x ROIIC
Investment needed for growth g = NOPAT x g / ROIIC
```
Run: `python3 $LENS_HOME/tools/lens.py roiic --nopat <oldest..newest> --ic <same years>`

Then ask:
- Is ROIIC above, at or below ROIC? A persistent ROIIC < ROIC means ROIC is about to fall.
- Is the ROIIC jump capital efficiency (durable) or operating leverage (usually transitory)?
- **When ROIIC is meaningless:** if invested capital barely grew (or shrank) over the window, growth came from pricing, mix or operating leverage, and ROIIC prints absurd numbers (hundreds of percent, or negative). `lens.py roiic` warns you. Then judge incremental margins, pricing power and the moat instead, and let MEROI / implied CAP carry the value question. Pricing-led growth is only as durable as the moat that allows it.
- Does reinvestment rate x ROIIC reconcile with actual growth? Growth > ROIC needs outside capital.
- Maintenance vs growth spend (Greenwald method, "Underestimating the Red Queen"): growth capex = (5-yr avg net PP&E / sales) x change in sales. Maintenance often runs ~20% above depreciation; underestimating it overstates growth.

## Step 3. Read the price (expectations investing)

Source: *Expectations Investing*; "Market-Expected Return on Investment" (2021); "The Neglected Value Driver" (2026); "Opportunities and Expectations" (2026). Detail: `knowledge/VALUE_CREATION.md` sections 1, 5-7.

1. **Steady state** = NOPAT / k. **PVGO share** = 1 - steady state / enterprise value. The commodity P/E is 1/k (12.5x at 8%). Everything above it is the price of expected value creation.
2. **Market-implied CAP** (how many years of value creation the price assumes): consensus NOPAT growth for the visible years (name the source: company guidance, a named consensus provider, or "ASSUMPTION" if you built it), a reasonable growth rate after that, ROIIC reality-checked from step 2, k from a market-based cost of capital (risk-free + beta x Damodaran's implied ERP; most large, low-debt compounders land near 8-9%. Heavy debt or negative book equity raises equity risk: use enterprise value and WACC consistently, and stress k up 1-2 points), terminal growth ~ expected inflation, sector fade rate.
   `python3 $LENS_HOME/tools/lens.py implied-cap --price P --shares S --net-debt D --excess-cash C --nopat1 N --growth g1,g2,g3 --ext-growth g --roiic r --k k --fade f`
   Sector fade (US 1970-2024): staples 0.10, health care 0.18, discretionary 0.18, tech 0.20, industrials/materials 0.21, communication 0.22, energy 0.29, utilities 0.30, average 0.21. Most companies price in 5-20 years.
3. **MEROI**: the return on new investment the price requires. `lens.py meroi --growth g --roiic r --cap N --k k`. Compare MEROI with your evidence-based view of incremental returns: that gap is the expectations opportunity.
4. **Warranted P/E sanity check**: `lens.py pe-grid --k 0.08`. At ROIC = k growth is worth nothing (the treadmill); above it, value is very sensitive to growth (convex).

## Step 4. Outside view (base rates)

Source: *The Base Rate Book* (2016), "ROIC and the Investment Process" (2023), CAP paper (2026). Detail: `knowledge/VALUE_CREATION.md` section 8.

- **Sales growth by size**: `lens.py base-rate --sales <starting sales $M> --growth <your 10y CAGR>`. Median 10-yr real CAGR falls from 9.8% (under $325M sales) to 1.8% (over $25B). Sales-growth persistence is weak (3-yr correlation ~0.16): for 3+ year forecasts the base rate carries most of the weight.
- **ROIC transitions (3 yrs)**: 48% of top-quintile firms stay top, 15% fall to the bottom. Staying top paid ~20%/yr TSR; slipping one quintile ~7%; falling to the bottom about -11%.
- **Earnings growth** has almost no persistence. Never extrapolate EPS.
- **Mortality**: public companies have a ~10-year half-life. Perpetuity assumptions ignore that.
- State your forecast's percentile in the reference class: `lens.py base-rate --sales <$M> --growth <real 10y CAGR>` prints the share of firms that did at least that well. If the price needs top-decile growth for a decade, the risk is skewed down.

## Step 5. Moat (magnitude and duration of the spread)

Source: "Measuring the Moat" (2024). Full checklist: `knowledge/VALUE_CREATION.md` section 9.6.

Answer in writing:
- Industry map, profit pool, market-share stability (average absolute share change over 3-5 yrs), structure type (emerging, growing, mature, declining, fragmented, network).
- Barriers: supply-side scale, network effects, switching costs, incumbency (patents, licenses, learning curve), distribution access, regulation. Minimum efficient scale vs addressable market.
- Value stick: does the firm raise willingness to pay or lower willingness to sell, or just use pricing power?
- Disruption: is sustaining innovation outrunning what customers need?
- **Moat trend: Widening / Stable / Narrowing / Negative**, with the one fact that drives it. Scan for leading signs (regulator admitting a rival, a standard change, a competitor leapfrog), not earnings.
- Does the moat answer justify a fade slower than the sector default? If not, use the default.

## Step 6. Capital allocation

Source: "Capital Allocation" (2025), "Which One Is It?" (2024), SBC (2023). Detail: `knowledge/VALUE_CREATION.md` section 10.

- Incremental investment rates per $1 of sales change (fixed capital, working capital, intangibles, M&A) over 5 years. Where does the money actually go?
- Buybacks: only below value and when nothing better exists (the golden rule). Issuing via SBC and buying back at the same time means one of them destroys value.
- M&A: premium vs PV of after-tax synergies; SVAR (premium / buyer market cap, cash deals). Bolt-on, cash, low premium = better reference class.
- Incentives tied to ROIC and per-share value? Five principles: zero-based allocation, fund strategies not projects, no rationing but adequate returns, zero tolerance for bad growth, act when price and value diverge.

## Step 7. Turbo trigger and scenarios

- Find the **turbo trigger**: the value trigger (sales, costs or investment efficiency) whose plausible range moves value most. Usually sales.
- Build 3-4 scenarios with numerical probabilities summing to 100% and a value per share each (`lens.py value --shares ... --nopat1 ... --growth ... --roiic ... --k ... --fade ...` per scenario). Expected value = sum of probability x value. Compare with price, after tax.
- Downside: size, probability, permanent or temporary? Any leverage that turns a bad year into permanent loss?

## Step 8. Edge (who is on the other side?)

Source: "Who Is on the Other Side?" Detail: `knowledge/DECISION_MAKING.md` model 8.
One sentence of variant perception + its source: **B**ehavioral (crowd overreaction, forced selling), **A**nalytical (you weigh the same info better), **I**nformational (you know something not yet in consensus), **T**echnical (index deletion, spin-off, liquidity). No source = no edge.

## Step 9. The Lens Card (output for company mode)

```
LENS CARD: <Company> (<TICKER>)  <date>  price <x>
ROIC as reported __% | economic __% | margin __% x turnover __x  -> <differentiation/cost>
ROIIC 3y __% | 5y __% | vs ROIC: <above/below>  | reinvestment __% -> implied growth __%
Price implies: PVGO __% of EV | implied CAP __ yrs (fade __) | MEROI __%
Base rate: your growth = __ percentile for size class (median __%)
Moat: <Widening/Stable/Narrowing/Negative> because <one fact>
Capital allocation: <grade A-D> because <one fact>
Turbo trigger: <...>  Scenarios: bull __% @ __ | base __% @ __ | bear __% @ __ -> EV __ vs price __ (gap __%)
Edge: <B/A/I/T> <one sentence> | or "no edge found"
Verdict: expectations look <too high / about right / too low>. Watch: <2-3 signposts with dates>
Sources: <filings and data used, with periods>
```

---

## Step 10. Decision gate (decide mode, and before ANY trade)

Detail: `knowledge/DECISION_MAKING.md` sections 3-6.

Run the 17-item checklist. A trade does not proceed with any item blank:
1. Variant perception + edge source (B/A/I/T)
2. What the price implies, and exactly where I differ
3. Who is on the other side and why they are wrong
4. Base rate for the key drivers; my forecast's percentile
5. Fade assumed vs sector base rate, and the mechanism that justifies it
6. Scenarios with probabilities, EV vs price after tax
7. Downside: size, probability, permanence, leverage
8. Confidence (H/M/L) on: reliability of evidence, range of reasonable opinion, responsiveness to new info
9. Target weight from the sizing rule (gap x confidence, capped). Written override, if any
10. Could I hold through a 50% drawdown at this weight?
11. Pre-mortem done, top 3 failure causes written
12. Strongest bear case written; facts separated from opinions
13. Am I reacting to a recent price move or a vivid story? 24 hours since any 10%+ move?
14. Rested and not rushed?
15. 3-5 signposts: objective, dated, material, with a probability
16. Sell triggers written now, before owning it
17. What does this trade add versus doing nothing?

**Pre-mortem (Gary Klein, as Mauboussin presents it):** imagine it is 1-3 years from now and the decision was a fiasco. Write every reason, fast and uncensored. Repeat from the view of a competitor, a regulator and a customer. Tag each: moat, management/capital allocation, valuation, balance sheet, macro/regulatory, my own error. Adjust thesis, size, signposts or entry price. For a sell, run it in reverse (imagine the stock tripled after you sold).

**Playbooks:**
- **BUY:** all 17 items done, EV gap clear after tax, confidence at least Medium on all three. Start below target weight if "responsiveness to new info" is low.
- **ADD:** EV gap widened AND no signpost broken AND confidence unchanged or higher. A falling price alone is not a reason.
- **HOLD:** the default. Review on signposts and schedule, not on price moves.
- **TRIM:** price at or above probability-weighted value and weight above rule, or a clearly better use of capital. Never trim only because it went up: the right tail is where compounders earn their keep.
- **SELL:** (1) price reached expected value, (2) a clearly better opportunity after tax, (3) expectations fell: a linchpin or signpost broke, including a negative moat trend. Be extra skeptical of your sells: research shows professional sells often do worse than random. Write the sell case with the same rigor as a buy.
- **After a 10%+ one-day move:** run the Man Overboard (down) or Celebrating the Summit (up) checklist in `knowledge/DECISION_MAKING.md` model 17 before acting.

**Sizing rule (ours, not Mauboussin's: he argues for sizing by edge x confidence, fractional Kelly, never leverage):** set a full-position cap for your book (for 8-10 holdings, 12-15%). Buy or add only with an EV gap of at least 15% after tax. Gap 15% = half of full, 30%+ = full. Multiply by confidence: High 1.0, Medium 0.66, Low 0.33. Write the result in checklist item 9; any override needs one written reason.

**What `decide ... HOLD` returns:** one of KEEP (thesis and signposts intact, price below or near expected value), TRIM (price above expected value, or weight above the sizing rule), or SELL (any of the three sell reasons, incl. a Negative moat). If the HOLD case fails the gate, say which item failed and which of TRIM or SELL follows. The output is the Lens Card, the verdict and the journal entry.

**Decision journal:** write the entry from `templates/decision-journal.md` for every BUY, ADD, TRIM, SELL and PASS. Record how you feel and the time. Passes are data too.

## Review mode

For each journal entry older than 90 days: score each signpost (Brier = (probability - outcome)^2), update probabilities, grade process A/B/C independent of outcome, place it in the 2x2 (good/bad process x good/bad outcome), write one lesson. Yearly: did sizing beat equal weight? Did trading beat doing nothing? What happened to the names you sold or passed on?

## Portfolio and watchlist modes

- **Portfolio:** for each holding, a one-line Lens Card: ROIC direction (3-yr), ROIIC vs ROIC, implied CAP and its change since last run, moat trend, flag. Flags: ROIIC < ROIC for 2+ periods, implied CAP up while moat flat (price ran ahead), moat Narrowing/Negative (escalate), SBC rising faster than buybacks, an acquisition with SVAR > 10%.
- **Watchlist:** score each name independently on fixed criteria first (moat strength and trend, ROIIC runway, capital allocation, balance sheet, base-rate plausibility of the bull case, PIE vs your view, edge, confidence), then rank by EV gap x confidence. Look for behavioral and technical setups in quality names: uniform pessimism, forced selling, spin-offs, index deletions.

## Red-flag phrases (stop and re-check)

"It's a great company" (without what's priced in) · "This time is different" · "I'm pretty sure" · "It's down 30%, so it's cheap" · "Let me lock in gains" · "Everyone I respect owns it" · "I was right, just early" · "Management has executed brilliantly" (on a few years) · "I need to do something".

---

*Mauboussin ROIC Lens, a free skill by Strategy Sprints. https://github.com/SimonTheSalesBooster/mauboussin-roic-lens*
