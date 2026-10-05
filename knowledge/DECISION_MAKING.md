# Michael J. Mauboussin: Decision-Making and Process Models for a Concentrated Compounder Portfolio

Scope: the *thinking* side of Mauboussin's work (judgment, probability, base rates, skill vs luck, edge, sizing, feedback, process). Value-creation and ROIC math are covered in a separate file. Everything below is paraphrased in our own words; direct quotes are kept under 20 words and attributed. Every model cites title + URL. Sources were read from primary PDFs (Morgan Stanley Counterpoint Global, Credit Suisse, Legg Mason, CSFB, BlueMountain) via the Michael Mauboussin archive and the Internet Archive where Morgan Stanley blocked direct download.

Written for: an investor who holds 8-9 high-quality companies for decades, centers analysis on ROIC/ROIIC, and keeps a ranked watchlist. Each model ends with "Ask at decision time" and "Apply to a concentrated compounder portfolio".

---

## 0. How to use this file

1. **Before any buy, add, trim or sell**: run the Master Decision Checklist (section 3), fill the Decision Journal entry (section 4), and for any new position or any add above the current weight, run a solo Pre-mortem (section 5).
2. **After a 10%+ one-day move (either way)**: use the READ-DO "Man Overboard / Celebrating the Summit" checklist (model 17) before touching the position.
3. **Quarterly**: score signposts with Brier scores, run the four-step performance decomposition (model 13), and review "decisions not taken" (watchlist passes).
4. **Yearly**: audit process vs outcome on every decision (good process/bad outcome is acceptable; bad process/good outcome is a warning).

---

## 1. The core idea in one paragraph

Mauboussin's work reduces investing to two jobs: **find edge** (a well-founded view that differs from what the price implies) and **size it properly** (bet more when edge and confidence are higher, never so much that a bad outcome ends the game). Everything else is machinery to make those two jobs less biased and less noisy: start from base rates (outside view), think in expected value rather than hit rate, express views as numerical probabilities, write them down, break theses into dated signposts you can score, update in proportion to evidence, know who is on the other side of your trade, and judge yourself on process because short-term outcomes are mostly luck.

---

## 2. The models

### Model 1. Inside view vs outside view (base rates)

- **Definition.** The inside view forecasts from the specifics of the case (management, product, your research). The outside view asks what happened to a large reference class of similar cases. Kahneman and Tversky: the best forecast blends both; most people under-weight the outside view.
- **How it works (4 steps, per Mauboussin citing Kahneman/Tversky).** (1) Choose a reference class: big enough to be statistically useful, narrow enough to be relevant. (2) Look at the full distribution of outcomes, not just the average (many are skewed). (3) Make your inside-view estimate. (4) Assess how reliable your prediction is and regress toward the base rate accordingly. Start with the statistics and then let intuition adjust ("disciplined intuition"); if you start with intuition you will pick data that supports it.
- **Biases it counters.** Overconfidence (specifically "overprecision"), planning fallacy, narrative seduction, confirmation bias, recency.
- **Ask at decision time.** "What happened to companies of this size, this growth rate, this ROIC level, over the next 5 to 10 years? Where in that distribution does my forecast sit, and why am I comfortable being there?"
- **Apply.** For every holding and watchlist name, write the base rate for the 3 drivers that matter most (5-year sales CAGR for that starting size, operating margin persistence, ROIC fade). If your model sits above the 90th percentile of the reference class, the thesis needs extraordinary evidence. Base rates for sales growth, margins, earnings growth and CFROI are in The Base Rate Book.
- **Sources.** "The Base Rate Book" (Credit Suisse, 2016) https://12mv2.files.wordpress.com/2024/04/16-09-26-the-base-rate-book__integrating-the-past-to-better-anticipate-the-future.pdf ; "Methods to Improve Decisions" (Credit Suisse, 2014) https://12mv2.files.wordpress.com/2024/04/14-02-24-methods-to-improve-decisions__five-common-mistakes-and-how-to-address-them.pdf ; Think Twice ch. 1 "The Outside View" (HBR Press, 2009) https://oreilly.com/library/view/think-twice/9781422155547

### Model 2. Bayes and base rates (prior + update)

- **Definition.** A base rate is your starting belief (prior). New, objective evidence updates it. Mauboussin stresses the mindset over the math: beliefs held lightly, revised in proportion to the weight of evidence (Tetlock: superforecasters rarely use the formula but update often and incrementally).
- **How it works.** Start from the reference-class distribution, then move only as far as the evidence's predictive weight justifies. Base rates are dynamic (they change as the world changes) and a forecast outside history is not impossible, only novel; growth and value creation are separate questions (fast growth at poor returns destroys value). The 2026 papers apply this to AI-era revenue forecasts: no U.S. public company from 1950 to 2025 grew sales at the pace some private AI forecasts imply from that starting size.
- **Strength vs weight of evidence.** Forecasters are overconfident when evidence is vivid but the sample small (7 heads in 10 flips) and underconfident when evidence is faint but the sample large (5,100 heads in 10,000). Weight matters more than vividness.
- **Biases it counters.** Base-rate neglect, conservatism (under-updating), over-reaction to vivid news, "this time is different".
- **Ask at decision time.** "What was my prior? What exactly did this new fact change, by how much, and is it a large sample or a vivid anecdote?"
- **Apply.** Treat each earnings report, capital-allocation decision or competitive event as evidence that nudges probabilities on specific signposts, not as a reason to flip the whole thesis. Frequent small updates beat rare big reversals; Tetlock's data showed frequency of updating was the single strongest behavioral predictor of accuracy.
- **Sources.** "Bayes and Base Rates" (Counterpoint Global, Feb 2026) https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_bayesandbaserates_ltr.pdf ; "Bayes and Base Rates 2.0" (May 2026) https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_bayesandbaserates2_ltr.pdf ; "BIN There, Done That" (2020) https://12mv2.files.wordpress.com/2024/04/20-03-19-bin-there-done-that__how-to-reduce-the-sources-of-forecasting-error.pdf

### Model 3. Expected value: probabilities AND payoffs (the Babe Ruth effect)

- **Definition.** Value is really expected value: a range of payoffs, each with a probability. How often you are right matters less than how much you make when right versus lose when wrong.
- **How it works.** Babe Ruth led the league in strikeouts and still had the highest slugging percentage in history. Taleb's example: 70% chance the market rises 1%, 30% chance it falls 10%, so the most likely outcome is up while the expected value is negative. Stocks "priced for perfection" can have a high-frequency good result and still a negative expected value; a beaten-down stock can disappoint most of the time and still offer positive expected value. Buffett (quoted by Mauboussin): weigh probability of loss times loss against probability of gain times gain.
- **Four lessons from probabilistic games (gambling, horse racing, blackjack).** Focus (stay in your circle of competence), look at lots of situations (most are fairly priced), accept that favorable situations are rare, and exploit the investor's privilege of not having to ante: you can pass on unattractive bets and bet big on attractive ones.
- **Risk vs uncertainty vs unknown unknowns.** With risk you know the outcomes, not which one occurs; with uncertainty you don't know the full range; beyond that lies ignorance. Margin of safety protects against all three.
- **Biases it counters.** Loss aversion (the urge to be right often), prospect-theory behavior (selling winners early, holding losers long), favorite-longshot bias, confusing frequency with magnitude.
- **Ask at decision time.** "Write 3 to 5 scenarios with probabilities summing to 100% and a value per share for each. Is the probability-weighted value meaningfully above price? What is the downside scenario's loss and probability?"
- **Apply.** For quality compounders, the payoff distribution is right-skewed: the big money comes from a few holdings compounding for decades. That argues for letting winners run (do not trim just because a position is up) and for judging the portfolio on slugging ratio, not batting average.
- **Sources.** "Probabilities and Payoffs" (Counterpoint Global, Feb 19 2025) https://www.morganstanley.com/im/publication/insights/articles/article_probabilitiesandpayoffs.pdf ; "The Babe Ruth Effect: Frequency versus Magnitude" (CSFB, 2002) https://12mv2.files.wordpress.com/2024/04/02-01-29-the-babe-ruth-effect__frequency-versus-magnitude.pdf ; More Than You Know (Columbia UP) https://www.michaelmauboussin.com/

### Model 4. Probability vs confidence (second-order uncertainty)

- **Definition.** Probability is your estimate that something is true. Confidence is how sound your basis is for that estimate. They are distinct and often blended by accident. Two ideas can have the same discount to expected value but very different confidence.
- **How it works.** Friedman and Zeckhauser's three dimensions, as used by Mauboussin: (1) **Reliability of evidence**: can I defend this with substantial facts (facts should outweigh opinion)? (2) **Range of reasonable opinion**: would reasonable people give very different answers (true for complex adaptive systems)? (3) **Responsiveness to new information**: would more study likely change my view much, and is that study worth its cost?
- **Biases it counters.** Overconfidence from fluent stories (Kahneman: confidence is a feeling of coherence, not accuracy); false precision.
- **Ask at decision time.** "Score this thesis High/Medium/Low on each of the three confidence dimensions. Is my position size consistent with my confidence, not just my probability?"
- **Apply.** Use confidence as a sizing input: same expected-value gap, higher confidence earns the larger weight. Low confidence on "responsiveness" means do more homework before sizing up; low on "range of opinion" means accept a smaller weight or demand a bigger margin of safety.
- **Sources.** "Confidence: Methods to Assess Confidence Under Uncertainty" (Counterpoint Global, 2023) https://12mv2.files.wordpress.com/2024/04/23-03-22-confidence__methods-to-assess-confidence-under-uncertainty.pdf ; "Probabilities and Payoffs" (2025, URL above).

### Model 5. Words to numbers (numerical probabilities)

- **Definition.** Replace vague phrases ("good chance", "might", "we believe") with numbers.
- **How it works.** Surveys show huge spread in how people read the same word ("might happen" spanned roughly 10% to 70%; the CIA's Sherman Kent found "probable" read anywhere from 25% to 90%). Words also let you dodge accountability afterward with stories like "almost right", "right but early", or "an unforeseeable event". Barbara Mellers: we find prediction hard but explanation easy.
- **Ask at decision time.** "Restate every key claim as: outcome, by date, with probability."
- **Apply.** Ban adjectives in the journal. "Free cash flow per share compounds above 12% through FY2028: 65%" beats "strong growth likely".
- **Sources.** "Probabilities and Payoffs" (2025); "Methods to Improve Decisions" (2014), URLs above.

### Model 6. Calibration, Brier scores and signposts (feedback that actually teaches)

- **Definition.** Calibration: when you say 70%, it happens about 70% of the time. Discrimination: you give higher probabilities to things that happen. The Brier score measures both (lower is better, like golf).
- **How it works.** Feedback in investing is noisy and slow. Fix noise by scoring probabilities instead of words; fix lag by breaking the thesis into **signposts**: each must be (1) objectively verifiable, (2) dated, (3) material to the thesis, and (4) carry a probability. Example pattern: "Company will divest division X for $1bn+ by year-end: 80%." Overconfidence is the default (in a classic test, people "100% sure" were right 77% of the time), but feedback measurably improves calibration (weather forecasters improved after a year of feedback).
- **Linchpin analysis (from intelligence analysis).** Identify key drivers; state the working assumptions (linchpins) about each; give evidence for each; list the indicators that would make a linchpin unreliable; ask which dramatic events would reverse the outcome.
- **Biases it counters.** Hindsight bias, outcome bias, motivated reasoning, overconfidence.
- **Ask at decision time.** "What 3 to 5 signposts will tell me in the next 4 to 8 quarters whether my variant view is right? What probability do I put on each?"
- **Apply.** For a compounder, natural signposts are ROIIC on the last 3 years of incremental capital, organic growth vs plan, reinvestment rate, pricing actions holding, competitor entry, capital-allocation choices. A moat-trend signal is a signpost: if a linchpin (e.g. "no credible substitute enters the core market") breaks, the thesis is broken regardless of current earnings.
- **Sources.** "Feedback: Information as a Basis for Improvement" (Counterpoint Global, 2022) https://12mv2.files.wordpress.com/2024/04/22-03-16-feedback__information-as-a-basis-for-improvement.pdf ; "IQ versus RQ" (Credit Suisse, 2015) https://12mv2.files.wordpress.com/2024/04/15-05-12-iq-versus-rq__differentiating-smarts-from-decision-making-skills.pdf ; "Sharpening Your Forecasting Skills" (2015) https://12mv2.files.wordpress.com/2024/04/15-09-28-sharpening-your-forecasting-skills__foresight-is-a-measurable-skill-that-you-can-cultivate.pdf ; calibration self-test https://www.confidence.success-equation.com

### Model 7. The BIN model: Bias, Information, Noise

- **Definition.** Forecast error has three sources: bias (systematic tilt), lack of information, and noise (random scatter in judgment). In the Good Judgment Project data, the gap between superforecasters and others was driven more by noise; reducing noise was roughly twice as effective as reducing bias or adding information.
- **Noise reducers.** (1) Combine independent judgments (wisdom of crowds; errors cancel only if independent). (2) Use algorithms/rules where cause and effect is clear (checklists, rule-based sizing), with a small human override ("disciplined intuition"). (3) Mediating Assessments Protocol: define criteria in advance, score each independently with facts, discuss only after all scores are in.
- **Bias reducers.** Base rates, pre-mortems (shown to debias more reliably than listing pros and cons), red teams, signposts with feedback. Note: teaching people *about* biases is cheap and nearly useless; teaching *methods* works.
- **Information.** Get legitimate information early when affordable, update promptly, and weight evidence correctly (strength vs weight, Model 2).
- **Position sizing is a noise hotspot.** Research cited: managers leave returns on the table by not following the sizes their own process implies; and in a study of 4.4 million institutional trades, managers' buys added value but their sells were worse than selling a random holding.
- **Ask at decision time.** "If I scored this same stock on a different day, in a different mood, would I reach the same weight? Did I score the criteria before forming an overall view?"
- **Apply.** Build a fixed scorecard for every holding and watchlist name (moat, ROIIC, reinvestment runway, management capital allocation, balance sheet, valuation gap, confidence). Score each line independently, then rank. Derive target weights from a rule and allow only small, written-down overrides.
- **Sources.** "BIN There, Done That" (Counterpoint Global, 2020), URL above.

### Model 8. Who is on the other side? Four sources of inefficiency (BAIT)

- **Definition.** Every trade has a counterparty. Excess return requires a reason the price is wrong *and* a reason you are the one who is right. The lineage goes back to Jack Treynor (writing as "Walter Bagehot", "The Only Game in Town", 1971): market makers lose to informed traders and recoup from liquidity traders, so ask who is informed.
- **The four sources.**
  - **Behavioral**: over-extrapolation and performance chasing, sentiment extremes, bubbles (Kindleberger/Minsky phases: displacement, boom, mania, distress, panic), diversity breakdowns, contagious narratives. The most durable source, but hardest to capture because it requires standing apart from the crowd through underperformance.
  - **Analytical**: same information, better processing. Better weighting of information, better updating, **time arbitrage** (the market prices short-term noise as if it were long-term signal), anticipating narrative shifts.
  - **Informational**: legally obtained information others lack, attention gaps (investors under-react to non-salient information), complex information the market digests slowly.
  - **Technical**: forced buyers/sellers (index changes, margin calls, mandate limits, spin-offs), fund flows, arbitrageurs out of capital.
- **Time arbitrage needs three things.** You can separate signal from noise; the signal eventually shows up; your capital is patient enough to wait. Keynes's warning (quoted by Mauboussin): the long-term investor will look eccentric and "will not receive much mercy" in the short run.
- **Easy games.** Like poker: you profit by playing where differential skill exists and you are among the better players. As weaker players move to index funds, the remaining game can get harder.
- **Mauboussin's 2026 checklist (paraphrased).** Are investors over-extrapolating? Is there performance chasing? Are sentiment readings extreme? Are views correlated (fragile)? Do you have a different time horizon? Can you hold through idiosyncratic risk and drawdowns? Are you analytically better than your counterparties? Are you weighting information differently and more precisely? Are you updating accurately? Will the narrative change? Do you understand a complex situation better? Do you legally have information others lack? Are you attending to all relevant information? Are you trading against forced buyers/sellers or flows? Can you step in when arbitrageurs are tapped out?
- **Ask at decision time.** "Which of B, A, I or T is my edge here, in one sentence? Who is selling to me and why are they wrong?" If you can't answer, assume you are the patsy (Buffett's poker line).
- **Apply.** For long-duration compounders the realistic edges are **analytical + time arbitrage** (better read of reinvestment runway and moat durability than a market fixated on next quarter) and **behavioral** (buying when a quality name sells off on a temporary issue). Document the claimed source of edge for each holding so you can later measure which edge types actually paid.
- **Sources.** "Who Is On the Other Side? A Framework for Understanding Market (In)Efficiency" (Counterpoint Global, Jan 2026) https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_whoisontheotherside.pdf ; "Who Is On the Other Side? You Need Good BAIT to Land a Winner" (BlueMountain, 2019) https://12mv2.files.wordpress.com/2024/04/19-02-12-who-is-on-the-other-side__you-need-good-bait-to-land-a-winner.pdf ; "Looking for Easy Games" (Credit Suisse, 2017) https://12mv2.files.wordpress.com/2024/04/17-01-04-looking-for-easy-games__how-passive-investing-shapes-active-management.pdf ; "Looking for Easy Games in Bonds" (2019) https://12mv2.files.wordpress.com/2024/04/19-04-16-looking-for-easy-games-in-bonds.pdf ; Treynor background https://en.wikipedia.org/wiki/Treynor_dealer_model

### Model 9. Expectations investing (decision side): read the price first

- **Definition.** Don't ask "is this a great company?" Ask "what future does today's price already imply, and how likely is a revision to those expectations?" Mauboussin's often-repeated line: the biggest error is not separating knowledge of fundamentals from the expectations in the price.
- **How it works.** Reverse-engineer price-implied expectations (sales growth, margins, investment, duration of value creation). Identify which value trigger matters most. Your edge is a well-founded view on how those expectations will be revised.
- **Buy / sell rules (Expectations Investing).** Buy when there is a sufficient gap between expected value and price (margin of safety). Sell for one of three reasons: (1) price reaches your expected value, (2) a clearly more attractive opportunity exists (after taxes and costs), or (3) your expectations have fallen.
- **The quality trap.** Buying the highest-return businesses does not by itself produce excess returns; the market rewards *improvement* and punishes *decline* in economic returns relative to what was priced. Graham's moral, quoted by Mauboussin: obvious growth prospects do not translate into obvious profits.
- **Ask at decision time.** "What do I have to believe to justify today's price? Is my view different from that, and on which driver?"
- **Apply.** For each holding, keep the price-implied growth/ROIC assumption next to your own. A great compounder can be a poor buy at a price that already discounts a decade of excellence; it can still be a hold if the expected return beats your hurdle and alternatives after tax.
- **Sources.** Expectations Investing, revised ed. (Columbia Business School Publishing, 2021), excerpt https://www.michaelmauboussin.com/s/EIexcerpt.pdf ; "Thirty Years: Ten Attributes of Great Investors" (Credit Suisse, 2016) https://12mv2.files.wordpress.com/2024/04/16-08-04-thirty-years__reflections-on-the-ten-attributes-of-great-investors.pdf ; "Economic Returns, Reversion to the Mean, and Total Shareholder Returns" (2013) https://12mv2.files.wordpress.com/2024/04/13-12-06-economic-returns-reversion-to-the-mean-and-total-shareholder-returns__anticipating-change-is-hard-but-profitable.pdf ; "The Importance of Expectations" (Legg Mason, 2012) https://12mv2.files.wordpress.com/2024/04/12-08-21-the-importance-of-expectations__the-question-that-bears-repeating__whats-priced-in.pdf

### Model 10. Skill vs luck: the luck-skill continuum

- **Definition.** Outcomes mix skill and luck. Place an activity on a continuum from pure luck (roulette) to pure skill (chess). Investing over short horizons sits much closer to luck.
- **Two-jar intuition.** Treat each result as a draw from a "skill jar" plus a draw from a "luck jar". Where luck is large, results tell you little about skill, and samples must be large.
- **How to weight inside vs outside view.** Where skill dominates, trust the specifics; where luck dominates, stay close to the base rate. A quick test (Success Equation): can you lose on purpose? If yes, there is skill in the activity.
- **True-skill estimate (James-Stein shrinkage).** Estimated skill = grand average + shrinkage factor x (observed - grand average). The shrinkage factor is roughly the correlation of results from one period to the next (near 1 for violinists, near 0.1 for one-year fund excess returns).
- **Biases it counters.** Outcome bias, the "interpreter" (our brain's instant cause-and-effect stories), halo effect, survivorship bias.
- **Ask at decision time.** "How much of this result (a holding's 3-year run, a management team's track record, my own recent performance) is luck? What would the result regress toward?"
- **Apply.** Judge a CEO's capital allocation on decision quality and multi-cycle evidence, not on one great acquisition. Judge your own portfolio over 5+ years and by process audits, not by one good or bad year.
- **Sources.** The Success Equation (HBR Press, 2012); Talk at Google "The Success Equation: Untangling Skill and Luck" https://www.youtube.com/watch?v=1JLfqBsX5Lc ; "Untangling Skill and Luck" (Legg Mason, 2010) https://12mv2.files.wordpress.com/2024/04/10-07-15-untangling-skill-and-luck__how-to-think-about-outcomes-past-present-and-future.pdf ; "Outcome Bias and the Interpreter" (Credit Suisse, 2013) https://12mv2.files.wordpress.com/2024/04/13-10-15-outcome-bias-and-the-interpreter__how-our-minds-confuse-skill-and-luck.pdf ; The Base Rate Book (2016), URL above.

### Model 11. The paradox of skill

- **Definition.** As the absolute skill of all participants rises and converges, relative skill differences shrink, so luck decides more outcomes. Investing has a surplus of skill, not a shortage.
- **How it works.** Mauboussin shows falling variance of batting averages in baseball over a century, and the same dynamic in markets: smart, well-resourced investors offset one another. The fix is to choose games where you can be the best player and be clear why you are on the right side of the trade.
- **Ask at decision time.** "Is this a crowded, well-covered name where everyone smart has the same model? If so, what is my *differential* insight?"
- **Apply.** Mega-cap quality names are heavily analyzed; edge there usually comes from horizon (time arbitrage) and temperament, not information. Smaller or more complex compounders may offer analytical edge.
- **Sources.** "Alpha and the Paradox of Skill" (Credit Suisse, 2013) https://12mv2.files.wordpress.com/2024/04/13-07-15-alpha-and-the-paradox-of-skill__results-reflect-your-skill-and-the-game-you-are-playing.pdf ; "Understanding Skill" (2015) https://12mv2.files.wordpress.com/2024/04/15-07-22-understanding-skill__a-paradox-plus-qualitative-and-quantitative-approaches.pdf

### Model 12. Regression (reversion) to the mean: fundamentals vs stock returns

- **Definition.** Extreme results tend to be followed by results with an expected value closer to the average. Two questions matter: how fast, and to which mean.
- **How it works.** The correlation of a metric from one period to the next tells you the pace (low correlation = fast reversion). Sales growth is much less persistent than margins or ROIC. High ROICs do fade on average, though some companies persist beyond what chance explains; Mauboussin's research found it hard to identify the persistence factors in advance. For stock returns, past winners and losers tend to partially reverse (De Bondt/Thaler), though averages are pulled up by a few outliers while the median loser keeps doing poorly.
- **Biases it counters.** Recency and extrapolation, the "hot hand" in managers and stocks, the urge to act after extremes.
- **Ask at decision time.** "What fade rate for ROIC, margins and growth does my model assume vs the base rate? What explains persistence for *this* company (a mechanism, not an adjective)?"
- **Apply.** For a compounder, the bet is precisely that ROIC and reinvestment persist longer than the base rate. Write the mechanism (switching costs, scale, network, brand, regulation) and the signpost that would show the fade starting. Fading ROIIC is the earliest numerical warning.
- **Sources.** "How to Model Reversion to the Mean" (Credit Suisse, 2013) https://12mv2.files.wordpress.com/2024/04/13-09-17-how-to-model-reversion-to-the-mean__determing-how-fast-and-to-what-mean-results-revert.pdf ; "Death, Taxes, and Reversion to the Mean" (Legg Mason, 2007) https://12mv2.files.wordpress.com/2024/04/07-12-14-death-taxes-and-reversion-to-the-mean__roic-patterns__luck-persistence-and-what-to-do-about-it.pdf ; "Economic Returns, Reversion to the Mean, and TSR" (2013), URL above; "Drawdowns and Recoveries" (2025), URL in model 16.

### Model 13. Skill expression: batting average, slugging, dispersion, the fundamental law

- **Definition.** Grinold's fundamental law: information ratio = skill (information coefficient) x square root of breadth (number of independent bets). Skill splits into **batting average** (share of decisions that worked) and **slugging ratio** (average gain on winners / average loss on losers). Opportunity is best measured by **dispersion** of returns: when returns are spread out, skill can show; when they bunch up, it can't.
- **Four-step self-diagnostic.** (1) Security selection: equal-weight your starting holdings and compare to benchmark; compute batting average. (2) Position sizing: compare actual starting weights (held untouched) vs equal weight; tells you if sizing added value. (3) Portfolio activity: compare actual returns vs the do-nothing portfolio; isolate buys and sells. (4) Opportunity set: were you active where dispersion was high?
- **Ask at decision time.** "Is my sizing adding value vs equal weight? Is my trading adding value vs doing nothing?"
- **Apply.** A concentrated portfolio has low breadth, so each decision must carry high skill and the process must be very disciplined. Run steps 2 and 3 annually; if "doing nothing" beat your actual activity, trade less.
- **Sources.** "Dispersion & Alpha Conversion" (Counterpoint Global, 2020) https://12mv2.files.wordpress.com/2024/04/20-04-14-dispersion-alpha-conversion__how-dispersion-creates-the-opportunity-to-express-skill.pdf ; "Min(d)ing the Opportunity" (Credit Suisse, 2015) https://12mv2.files.wordpress.com/2024/04/15-03-17-minding-the-opportunity__excess-returns-require-the-chance-to-apply-skill.pdf

### Model 14. Position sizing: Kelly criterion, geometric mean, volatility drag, ergodicity

- **Definition.** Kelly fraction = edge / odds. It maximizes long-run geometric growth of capital.
- **Lessons Mauboussin draws (even if you never compute Kelly).** (1) No edge, no bet. (2) Better ideas deserve bigger positions. (3) Over-betting is worse than under-betting: past a point, bigger bets reduce long-run wealth and raise ruin risk (several famous fund blow-ups were over-betting). In one experiment with a 60/40 coin, 28% of finance-literate participants went bust.
- **Caveats.** Inputs are estimates (estimation risk is large); full Kelly is very volatile so practitioners use fractional Kelly; multi-asset correlated portfolios are hard to optimize; you may need cash before "the long run".
- **Volatility drag.** Geometric return is roughly arithmetic return minus half the variance. +100% then -50% averages +25% arithmetic but 0% compounded. Wealth is built by the geometric mean.
- **Ergodicity.** Markets are largely non-ergodic: the average across many investors is not what one investor experiences over one lifetime, because outcomes are path-dependent. Avoiding ruin is worth paying for.
- **Keynes on concentration (quoted in "Size Matters").** Spreading money thinly over companies you know little about is not safety; a substantial stake where your information is adequate is better.
- **Ask at decision time.** "What is my edge (expected excess return) and how confident am I? Does the proposed weight survive a 50% drawdown in this name without forcing me to sell or lose sleep?"
- **Apply.** Rank holdings by (expected value gap x confidence); map ranks to target weights with a written rule and a hard cap per name. Size at fractional-Kelly intuition: meaningful, never all-in. Add to positions when the gap widens and confidence holds; trim when the gap closes, not because of a price move alone.
- **Sources.** "Size Matters: The Kelly Criterion and the Importance of Money Management" (Legg Mason, 2006) https://12mv2.files.wordpress.com/2024/04/06-02-01-size-matters__the-kelly-criterion-and-the-importance-of-money-management.pdf ; "Probabilities and Payoffs" (2025), URL above; "Thirty Years" attribute 9 (2016), URL above.

### Model 15. Concentration, active share and the "coffee can" (doing less)

- **Definition.** To beat an index you must differ from it. Active share (how different holdings are from the benchmark) and tracking error are reliable statistics; research Mauboussin summarizes shows high active share with moderate tracking error delivered excess returns on average, while "closet indexers" did not.
- **Coffee can lesson.** Investors frequently make changes, with good intentions, that subtract value (switching assets or managers after good or bad runs). Three lessons: respect reversion to the mean; resist acting for the sake of acting (always compare against the counterfactual of doing nothing); counter recency bias with the outside view. Evaluate over longer windows than three years.
- **Market concentration context.** Index concentration rises and falls; active managers historically struggled more when concentration was rising. In 2023 the top 10 U.S. stocks were about 27% of market cap but about 69% of economic profit, so concentration had a fundamental basis.
- **Ask at decision time.** "Am I changing this portfolio because the thesis changed or because the price did? What would have happened if I had done nothing over the last 3 years?"
- **Apply.** A concentrated compounder book is by design high active share. Its main enemy is activity: log every trade and compare with the do-nothing portfolio each year.
- **Sources.** "Seeking Portfolio Manager Skill" (Legg Mason, 2012) https://12mv2.files.wordpress.com/2024/04/12-02-24-seeking-portfolio-manager-skill__active-share-and-tracking-error-as-a-means-to-anticipate-alpha.pdf ; "The Coffee Can Approach" (Legg Mason, 2011) https://12mv2.files.wordpress.com/2024/04/11-03-25-the-coffee-can-approach__why-doing-less-can-leave-you-with-more.pdf ; "Stock Market Concentration: How Much Is Too Much?" (Counterpoint Global, 2024) https://www.morganstanley.com/im/publication/insights/articles/article_stockmarketconcentration.pdf

### Model 16. Drawdowns are the cost of compounding

- **Definition.** Large drawdowns are normal for the best long-term stocks and investors.
- **Key facts (paraphrased).** About 2% of U.S. listed companies produced roughly 90% of net wealth creation (Bessembinder data through 2024); the top six super-wealth creators had an average maximum drawdown around 80%. Median drawdown for 6,500 stocks (1985-2024) was about 85%, and more than half never regained prior highs. A hypothetical perfect-foresight portfolio still suffered a 76% drawdown in one five-year window. Munger: if you can't take a 50% decline calmly a few times a century, you'll get mediocre results.
- **What to check at a bottom (qualitative).** Is the cause cyclical or secular? Does the basic unit of analysis (unit economics) still work? How lumpy are required investments? Is the balance sheet strong and is capital available if needed? Is management clear-eyed and acting? (Example contrast: NVIDIA and Foot Locker both fell about 90%; one was cyclical, one secular.)
- **Averaging down.** Investors are about 50% more likely to buy more after a drop (it lowers their reference point and soothes loss aversion), and on average it did not help them. Bill Miller's "lowest average cost wins" works only with a correct thesis.
- **Ask at decision time.** "Is this drawdown thesis-breaking (secular, unit economics, moat) or thesis-neutral (cyclical, sentiment, multiple)? Which signpost has actually moved?"
- **Apply.** Pre-commit in writing that thesis-neutral drawdowns are add opportunities (if the value gap widened and confidence holds) and thesis-breaking signals are exits regardless of price. A deteriorating moat is thesis-breaking even while reported earnings still look fine (earnings lag moat erosion).
- **Sources.** "Drawdowns and Recoveries: Base Rates for Bottoms and Bounces" (Counterpoint Global, May 2025) https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_drawdownsandrecoveries_ltr.pdf ; "Probabilities and Payoffs" (2025), URL above.

### Model 17. Man Overboard and Celebrating the Summit (READ-DO checklists for big moves)

- **Definition.** A 10%+ one-day move relative to the market triggers strong emotion (shame/anger or pride), and emotional arousal and decision quality sit on opposite ends of a seesaw. Use a READ-DO checklist (read each step, then do it), as aviation does in emergencies.
- **Procedure (both papers, paraphrased).** (1) Was it a scheduled earnings release or a non-earnings event? (2) What was momentum going in (strong/neutral/weak)? (3) Valuation (cheap/neutral/expensive)? (4) Quality (high/neutral/low ROIC and value-creating investment)? (5) Look up the base rate of subsequent excess returns for that combination (the papers provide them for about 5,400 drops and 6,800 jumps, 1990s-2010s), noting that distributions are wide and right-skewed. (6) Only then revisit the thesis over the next 90 trading days.
- **Selling is harder than buying.** Gonzales: most climbing accidents happen on the descent. After a big gain, check whether price has reached expected value before celebrating.
- **Ask at decision time.** "Am I deciding inside 24 hours of the move? If so, have I run the checklist and written the base rate down first?"
- **Apply.** Adopt a 24-hour rule after a 10%+ relative move in a holding: no trade until checklist + journal entry are done. For quality names with cheap valuation after a non-earnings drop, the historical base rate leaned favorable; for expensive, low-quality names it leaned unfavorable.
- **Sources.** "Managing the Man Overboard Moment" (Credit Suisse, 2015) https://12mv2.files.wordpress.com/2024/04/15-01-15-managing-the-man-overboard-moment__making-an-informed-decision-after-a-large-price-drop.pdf ; "Celebrating the Summit" (Credit Suisse, 2016) https://12mv2.files.wordpress.com/2024/04/16-01-11-celebrating-the-summit__making-an-informed-decision-after-a-large-price-gain.pdf

### Model 18. Loss aversion, myopic loss aversion and time horizon

- **Definition.** Losses hurt about twice as much as equal gains (average coefficient about 2, median about 1.7, varying by person and rising after recent losses). Myopic loss aversion (Benartzi/Thaler): the more often you look, the more losses you see, and the more you suffer.
- **How it works.** Historical odds of a positive U.S. market return are roughly 55% for a day, 59% for a week, 63% for a month, 73% for a year. An experiment Mauboussin cites: people without normal fear responses earned more in a positive-EV game because they kept betting after losses; normal players retreated after losses.
- **Risk definition depends on horizon.** For short-term money, volatility is a fair risk measure; for long-term capital, risk is permanent loss of capital (Graham's margin of safety).
- **Ask at decision time.** "Would I make this decision if I hadn't looked at the price for six months? Am I reacting to recent losses?"
- **Apply.** Review the compounder portfolio on a fixed schedule (monthly or quarterly), not daily. Separate the short-horizon income/options activity from the decades-horizon book so short-term P&L noise doesn't leak into long-term decisions.
- **Sources.** "Probabilities and Payoffs" (2025); "Long-Term Investing: How I Learned to Stop Worrying and Ignore Volatility" (Legg Mason, 2008) https://12mv2.files.wordpress.com/2024/04/08-12-15-long-term-investing__how-i-learned-to-stop-worrying-and-ignore-volatility.pdf ; "Who Is On the Other Side?" (2026), URL above.

### Model 19. Avoid catastrophe: induction, leverage, incentives

- **Definition.** All great long-term records share one trait: survival. Catastrophes come from over-betting, which is fed by the problem of induction (assuming the future resembles the sampled past), leverage, and bad incentives.
- **The paradox of risk.** What looks least risky by past performance is often riskiest going forward, and vice versa.
- **Mauboussin's five suggestions (2008).** Decide whether you truly are a long-term investor and align policies to it; don't over-bet; reduce stress (exercise, social ties, sleep, diet); don't dwell on short-term moves; remember "this too shall pass".
- **Ask at decision time.** "What would have to be true for this to wipe out a large share of the portfolio? Is there leverage anywhere (mine or the company's) that turns a bad year into a permanent loss?"
- **Apply.** No margin in the compounder book; check each company's balance-sheet leverage and refinancing wall as part of the downside scenario.
- **Sources.** "Long-Term Investing" (2008), URL above; "Fat Tails and Nonlinearity" (Legg Mason, 2007) https://12mv2.files.wordpress.com/2024/04/07-12-20-fat-tails-and-nonlinearity__diversity-breakdowns-and-invisible-vulnerability.pdf ; "A Tail of Two Worlds: Fat Tails and Investing" (CSFB, 2002) https://12mv2.files.wordpress.com/2024/04/02-04-09-a-tail-of-two-worlds__fat-tails-and-investing.pdf

### Model 20. Wisdom (and madness) of crowds: diversity, aggregation, incentives

- **Definition.** Crowds (and markets) are wise when three conditions hold: **diversity** of views and models, a mechanism to **aggregate** them (prices), and **incentives** to be right. Break one, usually diversity, and the crowd turns mad.
- **How it works.** Individual errors can cancel out even when individuals are irrational, provided they are independent. Diversity breakdowns are non-linear: diversity can fall for a while with no visible effect, then a small further loss triggers a big move. Perpetual markets (stocks) are more prone to breakdowns than markets with dated outcomes (prediction/betting markets) because narratives can grow unchecked.
- **Practical signal (2026 paper).** A combination of uniformly bullish or bearish sentiment *and* extreme valuations often marks selling or buying opportunities.
- **Ask at decision time.** "Does everyone believe the same story about this company right now? Is valuation at an extreme consistent with that uniformity?"
- **Apply.** When a quality name is loved by everyone and priced for perfection, demand a larger expected-value gap to add, and consider trimming if the price reaches your expected value. When a quality name is universally hated for a temporary reason, that is where behavioral edge lives.
- **Sources.** "Explaining the Wisdom of Crowds" (Legg Mason, 2007) https://12mv2.files.wordpress.com/2024/04/07-03-20-explaining-the-wisdom-of-crowds__applying-the-logic-of-diversity.pdf ; "The Wisdom of Crowds in Markets" (Counterpoint Global, 2026) https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_thewisdomofcrowds_ltr.pdf ; "Animating Mr. Market" (Credit Suisse, 2015) https://12mv2.files.wordpress.com/2024/04/15-02-10-animating-mr.-market__adopting-a-proper-psychological-attitude.pdf

### Model 21. Reflexivity, narratives and belief contagion

- **Definition.** Soros's reflexivity (cited by Mauboussin): participants' views both reflect reality (cognitive function) and shape it (manipulative function), e.g. a high stock price lowers a company's cost of capital and lets it acquire, which can justify the price for a while. Narratives connect cause and effect and spread like disease through connected audiences.
- **How it works.** Separate **testable beliefs** (facts that can be disproved) from **distal beliefs** (opinions that can't easily be disproved); contagious distal beliefs drive bubbles. Anticipating how a company's narrative will change can be an analytical edge.
- **Ask at decision time.** "Highlight the facts in my thesis in one color and the opinions in another. Which dominates? Is the price being held up by a story the company can't keep validating?"
- **Apply.** For acquisitive compounders funded by high-priced stock, model the downside where the multiple falls and the acquisition engine slows (the reflexive loop reversing).
- **Sources.** "Who Is On the Other Side?" (2026), sections "The Power of Narratives" and "How Beliefs Spread", URL above; "Methods to Improve Decisions" (2014) on facts vs opinions, URL above.

### Model 22. Complex adaptive systems and the Santa Fe Institute lens

- **Definition.** Markets and industries are complex adaptive systems: many interacting, adapting agents produce emergent behavior that can't be deduced from studying any single agent. Cause and effect are non-linear, and critical points produce fat tails.
- **Implications for decisions.** Forecasts in these systems are poor, so prefer ranges and probabilities to point estimates; respect phase transitions; be a "fox" (many models, update readily) rather than a "hedgehog" (one big idea). Munger's latticework argument: one model for every problem is a dumb approach.
- **Ask at decision time.** "Which other discipline's model would describe this business differently (ecology, network effects, biology of competition)? What small change could flip this industry's state?"
- **Apply.** Look for industries where the "state" can tip: platform shifts, regulatory changes, a substitute crossing a quality threshold. These are the events a moat review must scan for.
- **Sources.** "Importance of Diverse Thinking: Why the Santa Fe Institute Can Make You a Better Investor" (Legg Mason, 2007) https://12mv2.files.wordpress.com/2024/04/07-01-16-importance-of-diverse-thinking__why-the-santa-fe-institute-can-make-you-a-better-investor.pdf ; "Shift Happens: Markets as a Complex Adaptive System" (CSFB, 1997) https://12mv2.files.wordpress.com/2024/04/97-10-21-shift-happens__on-a-new-paradigm-of-the-markets-as-a-complex-adaptive-system.pdf ; Talk at the Santa Fe Institute (2006) https://www.youtube.com/watch?v=TaOu6hpoVFg ; Think Twice ch. 5 "More Is Different" and ch. 7 "Grand Ah-Whooms" (phase transitions).

### Model 23. Superforecasting traits and judgment stages (Tetlock connection)

- **Definition.** About 2% of Good Judgment Project forecasters ("superforecasters") were consistently better. Traits: actively open-minded, intellectually humble, numerate, frequent and thoughtful updaters, hard-working, good in teams. Tetlock's line, quoted by Mauboussin: beliefs are hypotheses to test, not treasures to protect. Training in debiasing methods improved accuracy by about 10%.
- **Tetlock's judgment matrix (via Mauboussin).** Three skills (identifying causality, using reference classes, integrating new information) at three stages: beginner (superficial, stuck in inside view, over/under-react), good-enough (point-counterpoint, overcompensating or stuck in outside view), elite (shrewd causal integration, nuanced blend of inside and outside views, accurate updating). Most of us plateau at the middle stage.
- **IQ vs RQ.** Intelligence is horsepower; rationality is output. Rationality can be improved by keeping score, using base rates, and updating probabilities.
- **Ask at decision time.** "Which column of the matrix am I weakest on for this decision: causality, reference class, or updating?"
- **Apply.** Use the journal and Brier scores to find your personal weak column and train it deliberately.
- **Sources.** "Cultivating Your Judgment Skills" (Credit Suisse, 2013) https://12mv2.files.wordpress.com/2024/04/13-05-07-cultivating-your-judgment-skills__a-framework-for-improving-the-quality-of-decisions.pdf ; "Sharpening Your Forecasting Skills" (2015), URL above; "IQ versus RQ" (2015), URL above.

### Model 24. Pattern recognition: experience is not expertise

- **Definition.** Intuition (pattern recognition) works in stable environments with clear cause and effect and timely, accurate feedback (chess, music, many sports). It fails where causality is murky and feedback slow, yet it still *feels* reliable there.
- **How it works.** An expert is someone with a predictive model that works; many experienced people don't have one. Pattern recognition can be built for narrow parts of investing (e.g. judging fundamental drivers against base rates, M&A market reactions).
- **Ask at decision time.** "Is my gut feel here in a domain where I've had fast, accurate feedback? Have I recorded my intuitions before so I know my hit rate?"
- **Apply.** Journal intuitive calls separately and track their calibration; trust intuition only where the record earns it.
- **Sources.** "Pattern Recognition: Opportunities and Limits" (Counterpoint Global, 2023) https://12mv2.files.wordpress.com/2024/04/23-12-13-pattern-recognition__opportunities-and-limits.pdf ; Knowledge Project ep. 1 "When To Trust Your Gut" (Farnam Street) https://fs.blog/knowledge-project/michael-mauboussin/ ; Think Twice ch. 3 "The Expert Squeeze".

### Model 25. Situation, stress and environment

- **Definition.** We underestimate how strongly the situation shapes decisions (fundamental attribution error). Some stress sharpens focus; chronic stress degrades decisions fast (Sapolsky). Firms drift from their stated process under external pressure (e.g. "long-term" managers who turn short-term after a bad stretch).
- **Ask at decision time.** "Is my actual behavior congruent with my stated process? What is my physical and emotional state right now?"
- **Apply.** Never make portfolio changes when tired, rushed or after a bad day; record state in the journal. Use checklists as guardrails that keep behavior aligned with stated principles.
- **Sources.** "Methods to Improve Decisions" (2014), mistake #5, URL above; Think Twice ch. 4 "Situational Awareness"; "Long-Term Investing" (2008), URL above.

### Model 26. Red team, linchpins and "consider the opposite"

- **Definition.** Mind-sets (a set of expectations through which you see the world) are useful until the world changes; experts with the most knowledge may have the most to unlearn (Heuer, CIA). A red team argues against the prevailing view using linchpin analysis.
- **Rules.** Separate facts from opinions explicitly; facts rule. The red team should be credible and not the main advocates of the thesis.
- **Ask at decision time.** "Write the strongest bear case as if I were short this stock. Which of my linchpins does it attack, and what evidence would settle it?"
- **Apply.** For a solo investor: once a year per holding, write the short thesis yourself, or ask a trusted peer or an AI model to argue it, then update probabilities on the linchpins.
- **Sources.** "Methods to Improve Decisions" (2014), mistake #3; "Feedback" (2022), linchpin analysis; URLs above.

### Model 27. Thirty years of lessons: ten attributes of great fundamental investors

Paraphrased list: (1) be numerate and understand accounting; (2) understand value as the present value of free cash flow; (3) assess strategy (how the business makes money and sustains it); (4) compare expectations vs fundamentals; (5) think probabilistically; (6) update views effectively; (7) beware behavioral biases; (8) know the difference between information and influence (social proof can masquerade as information); (9) size positions to maximize the payoff from edge; (10) read widely and keep an open mind. Puggy Pearson's gambling summary, quoted by Mauboussin: know the 60-40 end of a proposition, money management, and knowing yourself.
- **Source.** "Thirty Years: Reflections on the Ten Attributes of Great Investors" (Credit Suisse, 2016), URL above.

### Book map (decision-making content)

- **More Than You Know** (Columbia UP; essays in four parts: investment philosophy, psychology of investing, innovation and competitive strategy, science and complexity theory). Process over outcome, Babe Ruth effect, expected value, wisdom of crowds, complex adaptive systems. https://www.michaelmauboussin.com/ ; review https://www.fool.com/investing/general/2006/09/15/foolish-book-review-quotmore-than-you-knowquot.aspx
- **Think Twice** (HBR Press, 2009): eight decision mistakes and fixes: The Outside View; Open to Options (anchoring, too few alternatives); The Expert Squeeze (when algorithms and crowds beat experts); Situational Awareness; More Is Different (complex systems); Evidence of Circumstance (attributes vs circumstances, causality); Grand Ah-Whooms (phase transitions, fat tails); Sorting Luck from Skill. https://oreilly.com/library/view/think-twice/9781422155547 ; chapter list confirmed via https://www.jasoncollins.blog/posts/michael-mauboussins-think-twice-harnessing-the-power-of-counterintuition
- **The Success Equation** (HBR Press, 2012): luck-skill continuum, paradox of skill, two-jar model, regression toward the mean, useful statistics (persistent and predictive), improving skill vs coping with luck. Google talk https://www.youtube.com/watch?v=1JLfqBsX5Lc
- **Expectations Investing** (with Alfred Rappaport; revised 2021): price-implied expectations, value triggers, buy/sell/hold rules (decision side covered in Model 9). https://www.michaelmauboussin.com/s/EIexcerpt.pdf

---

## 3. Master Decision Checklist (DO-CONFIRM: run after analysis, before any trade)

**Edge and price**
1. In one sentence, what is my variant perception, and which source is it: behavioral, analytical, informational or technical? (Model 8)
2. What does today's price imply for growth, margins, ROIC and duration? Where exactly do I differ? (Model 9)
3. Who is selling to me (or buying from me), and why are they wrong? (Model 8)

**Outside view**
4. What is the base rate for my key drivers for this company's size and starting point? What percentile is my forecast? (Models 1, 2)
5. What fade rate does my model assume for ROIC/ROIIC vs the base rate, and what mechanism justifies persistence? (Model 12)

**Expected value**
6. Scenarios with probabilities summing to 100% and a value per share each. Probability-weighted value vs price, after tax. (Model 3)
7. Downside scenario: loss size, probability, and whether it is permanent. Any leverage that converts a bad year into permanent loss? (Models 3, 19)

**Confidence and sizing**
8. Confidence score on reliability of evidence, range of reasonable opinion, responsiveness to new info. (Model 4)
9. Target weight from my sizing rule (gap x confidence, capped). Written override, if any, and why. (Models 7, 14)
10. Could I hold through a 50% drawdown at this weight without being forced or tempted to sell? (Model 16)

**Debiasing**
11. Pre-mortem done (section 5)? Top three failure causes written down? (Model 26)
12. Strongest bear case written? Facts vs opinions separated? (Model 26)
13. Am I reacting to a recent price move, a recent loss, or a vivid story? Has 24 hours passed since any 10%+ move? (Models 17, 18)
14. Physical/emotional state OK (rested, not rushed)? (Model 25)

**Feedback**
15. Three to five signposts, each objective, dated, material, with a probability. (Model 6)
16. What would make me sell (thesis-break triggers), written now, before I own it? (Models 9, 16)
17. Compared with doing nothing, what does this trade add? (Models 13, 15)

---

## 4. Decision Journal template (Mauboussin's fields + FS template + his scoring additions)

Mauboussin's core instruction: when making a consequential decision, write down what you expect to happen, why, and with what probabilities; also note how you feel physically and emotionally, plus the date and time. The purpose is to defeat hindsight bias and "creeping determinism", and to make scoring possible. Record decisions not to act (watchlist passes) as well, and audit them later.

```
DECISION JOURNAL ENTRY
Date / time:
Ticker / company:
Decision: BUY | ADD | HOLD (reviewed) | TRIM | SELL | PASS (watchlist)
Size: from __% to __% of portfolio  (rule-implied weight: __%; override reason: ____)

1. Situation / context (what prompted this today):
2. Problem statement (the question I'm actually answering):
3. Variant perception (1 sentence) + edge source: Behavioral / Analytical / Informational / Technical
4. What the price implies (growth, margins, ROIC, duration):
5. Key variables / linchpins that govern the outcome:
6. Base rates consulted (reference class, distribution, my percentile):
7. Alternatives considered and why rejected (incl. "do nothing" and the next-best watchlist name):
8. Scenarios: | scenario | probability | value/share |  -> expected value vs price, after tax:
9. Confidence (H/M/L): reliability of evidence / range of opinion / responsiveness:
10. Signposts (objective, dated, material, probability):
    - S1: ________ by ____ : __%
    - S2: ________ by ____ : __%
    - S3: ________ by ____ : __%
11. Pre-mortem top 3 failure causes:
12. Pre-committed sell/trim triggers (thesis-break, price reaches EV, better opportunity):
13. Physical / emotional state (rested? stressed? recent gain/loss? rushed?):
14. Complications / what I don't know:

REVIEW (each quarter and at exit)
- Signpost outcomes + Brier scores:
- Updated probabilities and why:
- Process grade (independent of outcome): A/B/C
- Outcome: good/bad  -> quadrant: good process+good outcome / good process+bad outcome (variance) /
  bad process+good outcome (luck, fix process) / bad process+bad outcome
- Lesson:
```

Sources: "Methods to Improve Decisions" (2014) mistake #4; "Feedback" (2022); "Probabilities and Payoffs" (2025); FS decision journal template https://fs.blog/2014/02/decision-journal/ ; Mauboussin's recommendations as summarized by Farnam Street https://fs.blog/how-to-improve-the-quality-of-our-decision-making/

**Brier score for one binary signpost** (simple version): (probability - outcome)^2, where outcome = 1 if it happened, else 0. 0 is perfect, 1 is worst. Track average Brier and a calibration table (bucket forecasts at 50/60/70/80/90% and compare hit rates).

---

## 5. Pre-mortem procedure (Gary Klein, as presented by Mauboussin)

Mechanism: "prospective hindsight". Imagining that an event has already happened generates more, and more specific, explanations than predicting whether it will happen (Russo and Schoemaker found about 25% more reasons). Studies cited by Mauboussin find it debiases more reliably than listing pros and cons.

Six steps (adapted for a solo investor in brackets):
1. **Prepare.** Be familiar with the decision; pen and paper. [Write the thesis summary first.]
2. **Imagine a fiasco.** It is one to three years from now; the investment was a disaster, embarrassing enough that you don't want to talk about it. You can see the failure but not its causes.
3. **Generate reasons independently and silently.** About three minutes, write every reason it failed. [Solo: write fast and uncensored; then repeat once from the viewpoint of a competitor, a regulator and a customer.]
4. **Consolidate.** Go round one item at a time until every item from every list is captured. [Solo: merge into one list; tag each as moat, management/capital allocation, valuation, balance sheet, macro/regulatory, or my own error.]
5. **Revisit the plan.** Adjust the thesis, size, signposts or entry price to address the biggest risks.
6. **Review periodically.** Re-read the list at each quarterly review to keep the possibility of failure fresh.

Tip from Mauboussin: if your thesis is itself negative (e.g. a sell), run the exercise in reverse with a positive surprise to counter overconfidence in the bearish view.

Source: "Methods to Improve Decisions" (2014) mistake #2; "BIN There, Done That" (2020).

---

## 6. Playbooks for a concentrated compounder portfolio

### BUY (new position)
- Required: checklist 1-17 complete; edge source named; probability-weighted value at least a clear margin above price after tax; confidence at least Medium on all three dimensions; pre-mortem done; signposts set.
- Start below full target weight if confidence on "responsiveness to new information" is low (more homework likely to change your mind); scale to target as signposts are passed.

### ADD
- Add only when (a) the expected-value gap has widened *and* (b) no signpost has broken *and* (c) confidence is unchanged or higher. Price falling alone is not a reason; "lowest average cost wins" only with an intact thesis.
- After a 10%+ relative drop: Man Overboard checklist first (Model 17), classify cause as cyclical vs secular (Model 16).

### HOLD (most of the time)
- Default action. Compare against the do-nothing counterfactual (Model 15). Review signposts on a schedule, not on price moves (Model 18).

### TRIM
- Trim when the price has reached or exceeded your probability-weighted value and the position is above its rule-implied weight, or when a clearly better opportunity needs the capital (after tax). Never trim only because a position is up: the right tail is where compounders make their money (Model 3).

### SELL (the three Expectations Investing reasons, plus a thesis break)
1. Price reaches expected value (no gap left).
2. A clearly more attractive opportunity exists, net of taxes and costs.
3. Your expectations have fallen: a linchpin or signpost has broken. A negative moat trend counts as a broken linchpin even if earnings still look fine.
- Be extra skeptical of your sells: research cited in BIN found institutional buys added value while sells did worse than random. Write the sell case with the same rigor as a buy, and log what happened to sold names afterwards.

### SIZING
- Rule: weight proportional to (expected-value gap x confidence), with a per-name cap and a floor below which a position isn't worth holding in a concentrated book. Fractional-Kelly mindset: meaningful, never all-in; no leverage.
- Annual check: did sizing beat equal-weight? Did trading beat doing nothing? (Model 13)

### WATCHLIST RANKING
- Score each name with a fixed Mediating Assessments-style scorecard (score each criterion independently before forming an overall view): moat strength and trend, ROIIC/reinvestment runway, capital allocation record, balance sheet, base-rate plausibility of the bull case, price-implied expectations vs your view, edge source, confidence.
- Rank by expected-value gap x confidence. Record every "pass" decision in the journal and review it yearly (decisions not taken are data too).
- Look for behavioral and technical setups in quality names: uniform pessimism + low valuation, forced selling, spin-offs, index deletions.

---

## 7. Red-flag phrases (stop and re-check when you catch yourself thinking these)

- "It's a great company" (without a view of what's priced in): Model 9.
- "This time is different" / "no comparable company": Models 1, 2.
- "I'm pretty sure" / "good chance": Model 5.
- "It's down 30%, so it's cheap": Models 16, 17.
- "It's up a lot, let me lock in gains": Models 3, 17.
- "Everyone I respect owns it": Model 20 (information vs influence, Thirty Years attribute 8).
- "I was right, just early": Model 6 (explanation is easy).
- "Management has executed brilliantly" (based on a few years): Model 10.
- "I need to do something": Model 15.

---

## 8. Sources consulted (title + URL)

Primary PDFs read in full or in relevant sections:
- Who Is On the Other Side? A Framework for Understanding Market (In)Efficiency (Counterpoint Global, Jan 21 2026): https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_whoisontheotherside.pdf
- Bayes and Base Rates (Feb 10 2026): https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_bayesandbaserates_ltr.pdf
- Bayes and Base Rates 2.0 (May 13 2026): https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_bayesandbaserates2_ltr.pdf
- The Wisdom of Crowds in Markets (2026): https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_thewisdomofcrowds_ltr.pdf
- Probabilities and Payoffs (Feb 19 2025): https://www.morganstanley.com/im/publication/insights/articles/article_probabilitiesandpayoffs.pdf (also https://eatonvance.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_probabilitiesandpayoffs.pdf)
- Drawdowns and Recoveries (May 21 2025): https://www.morganstanley.com/content/dam/im/assets/publication/thought-leadership/consilient-observer/article_drawdownsandrecoveries_ltr.pdf
- Stock Market Concentration (2024): https://www.morganstanley.com/im/publication/insights/articles/article_stockmarketconcentration.pdf
- Pattern Recognition (2023), Confidence (2023), Feedback (2022), Turn and Face the Strange (2021), Myth Busting (2020), Dispersion & Alpha Conversion (2020), BIN There Done That (2020), Looking for Easy Games in Bonds (2019), Who Is On the Other Side? BAIT (2019), Winning the Easy Game (2017), Looking for Easy Games (2017), The Base Rate Book (2016), Thirty Years (2016), Celebrating the Summit (2016), Sharpening Your Forecasting Skills (2015), Understanding Skill (2015), IQ versus RQ (2015), Min(d)ing the Opportunity (2015), Animating Mr. Market (2015), Managing the Man Overboard Moment (2015), Methods to Improve Decisions (2014), Economic Returns/Reversion (2013), Outcome Bias and the Interpreter (2013), How to Model Reversion to the Mean (2013), Alpha and the Paradox of Skill (2013), Cultivating Your Judgment Skills (2013), Seeking Portfolio Manager Skill (2012), The Coffee Can Approach (2011), Untangling Skill and Luck (2010), Long-Term Investing (2008), Fat Tails and Nonlinearity (2007), Death Taxes and Reversion to the Mean (2007), Explaining the Wisdom of Crowds (2007), Importance of Diverse Thinking/SFI (2007), Size Matters/Kelly (2006), A Tail of Two Worlds (2002), The Babe Ruth Effect (2002). All at the https://12mv2.files.wordpress.com/2024/04/ mirror linked inline above (index: https://www.michaelmauboussin.com/archive-data.js).

Secondary / interview sources:
- Farnam Street: Mauboussin's behavioral economics reading list https://fs.blog/michael-mauboussins-behavioral-economics-reading-list/ (recommends Kahneman "Thinking, Fast and Slow", Bazerman "Judgment in Managerial Decision Making", Tetlock "Expert Political Judgment", Rosenzweig "The Halo Effect", Thaler "The Winner's Curse")
- Farnam Street decision journal https://fs.blog/2014/02/decision-journal/ ; Mauboussin on journals and checklists https://fs.blog/how-to-improve-the-quality-of-our-decision-making/
- Knowledge Project ep. 1 "When To Trust Your Gut" https://fs.blog/knowledge-project/michael-mauboussin/ ; ep. 28 "A Decision Making Jedi" transcript https://podcasts.happyscribe.com/the-knowledge-project-with-shane-parrish/28-michael-mauboussin-a-decision-making-jedi (stable vs unstable environments, apply algorithms first then allow small human adjustments, three tests of industry stability: entry/exit rates, market share volatility, profit pool shifts)
- Capital Allocators "Who's on the Other Side" https://www.capitalallocators.com/?p=40287 (episode page; not transcribed)
- Treynor dealer model background https://en.wikipedia.org/wiki/Treynor_dealer_model
- Think Twice chapter list https://www.jasoncollins.blog/posts/michael-mauboussins-think-twice-harnessing-the-power-of-counterintuition
- Expectations Investing sell rules confirmation https://cfapath.substack.com/p/expectations-investing ; excerpt https://www.michaelmauboussin.com/s/EIexcerpt.pdf
