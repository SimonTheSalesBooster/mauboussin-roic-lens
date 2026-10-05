# Mauboussin ROIC Lens

**Know what the price expects before you buy.**

A free Claude Code skill that runs every investment decision through Michael Mauboussin's ROIC thinking. Three commands to install. 19 self-tests check the math against the papers' own numbers. 🐬

You found a business with a 30% return on capital. Wonderful. So did everyone else. It's the number every quality investor repeats.. and the price heard it first.

Mauboussin and Callahan tested it. Buy any of the top four ROIC quintiles and hold three years: similar risk-adjusted returns. Only the bottom quintile clearly lagged. The money came from something else. **ROIC changing versus what the price expected.** 🐯

Microsoft shows it. From mid-2003 its new investments earned about 27% a year (18% once you count intangibles). A great business. Yet the mid-2003 price of about $26 already sat close to what those results turned out to be worth (about $29 a share at a 9.5% cost of equity). The excellence was priced in. A great business is not automatically a great stock.

The crowd asks "is it a great business?" This skill asks two other questions, every time, in this order:
1. What does today's price expect? How much growth, at what return on new capital, for how many years?
2. Is that expectation more likely to be revised up or down.. and what evidence says so?

Answer both with numbers instead of adjectives, one page per company, and you stop buying stale stories. You buy gaps. 🌴

Not for you if you want a stock tip. It gives you a process, not a pick. Install below, then type `/mauboussin-lens MSFT`.

---

## What it does

| Mode | You type | You get |
|---|---|---|
| Company | `/mauboussin-lens MSFT` | A one-page Lens Card: ROIC (reported and economic), 3y/5y ROIIC, what the price implies (PVGO, implied competitive advantage period, MEROI), base-rate check, moat trend, capital allocation grade, scenarios, your edge |
| Decide | `/mauboussin-lens decide MSFT ADD` | The Lens Card plus a 17-item decision checklist, a pre-mortem and a decision journal entry. No blank items, or no trade |
| Portfolio | `/mauboussin-lens portfolio` | Every holding on one line, flagged when ROIIC drops below ROIC, the moat narrows, or the price runs ahead of the moat |
| Watchlist | `/mauboussin-lens watchlist` | Names ranked by expected-value gap x confidence, with the edge named |
| Review | `/mauboussin-lens review` | Your past decisions scored: signposts, Brier scores, process vs outcome |

## The 10 steps

1. **Standardize ROIC.** NOPAT / invested capital, excess cash out, intangibles capitalized. Microsoft's fiscal 2022 ROIC is 94%, 49%, 48% or 34%, depending on the question. Pick one.
2. **ROIIC and reinvestment.** Growth = reinvestment rate x ROIIC. ROIIC below ROIC means ROIC is about to fall.
3. **Read the price.** Steady state (NOPAT / k) plus growth opportunities. Solve for how many years of value creation the price assumes.
4. **Outside view.** Base rates for sales growth by company size, ROIC persistence by sector. Your forecast gets a percentile.
5. **Moat.** Measuring the Moat checklist. Trend: widening, stable, narrowing, negative.
6. **Capital allocation.** Where every dollar goes, buybacks below value only, M&A premium vs synergies.
7. **Turbo trigger and scenarios.** The one driver that moves value most. Probabilities that add to 100%.
8. **Edge.** Who is on the other side, and why are they wrong? Behavioral, analytical, informational or technical.
9. **Lens Card.** One page.
10. **Decision gate.** Checklist, pre-mortem, journal. Doing nothing is the default.

## The math is tested against the papers

`tools/lens.py` is plain Python with no dependencies. Its self-test reproduces the worked numbers in Mauboussin and Callahan's papers: the fade-model terminal values, the MEROI table, the warranted P/E grid.

```bash
python3 tools/lens.py selftest      # 19 checks against the papers, all must pass
python3 tools/lens.py implied-cap --price 100 --shares 50 --nopat1 300 \
  --growth 0.15,0.13,0.12 --ext-growth 0.10 --roiic 0.20 --k 0.08 --fade 0.20
```

## Install

```bash
git clone https://github.com/SimonTheSalesBooster/mauboussin-roic-lens ~/mauboussin-roic-lens
cp ~/mauboussin-roic-lens/mauboussin-lens.md ~/.claude/commands/
python3 ~/mauboussin-roic-lens/tools/lens.py selftest
```

Then in Claude Code: `/mauboussin-lens <TICKER>`

## What's in the repo

| File | What it is |
|---|---|
| `mauboussin-lens.md` | The skill |
| `tools/lens.py` | ROIIC, implied CAP, MEROI, scenario value, fade model, P/E grid, base-rate percentiles |
| `knowledge/VALUE_CREATION.md` | The value-creation model map: ROIC, intangibles, MEROI, expectations investing, fade, base rates, moat, capital allocation |
| `knowledge/DECISION_MAKING.md` | 27 decision models: base rates, expected value, edge, skill vs luck, sizing, pre-mortem, decision journal |
| `knowledge/PAPER_NOTES.md` | Paper-by-paper notes on 77+ papers, 1995 to 2026, each with "how to apply" |
| `knowledge/READING_LIST.md` | 181 research papers and 5 books, with links |
| `templates/decision-journal.md` | The journal entry |
| `examples/microsoft-from-the-papers.md` | One company through the lens, using only the papers' own numbers |

Everything is paraphrased in our own words, with every model linked to its source. Read the originals: they are free at https://www.michaelmauboussin.com and on Morgan Stanley's Counterpoint Global site.

---

## Who made this

**[Strategy Sprints](https://www.strategysprints.com)**, Simon Severino. We help B2B founders take control of sales. 2,400+ founders have gone through our programs.

Simon runs a concentrated compounding portfolio built on ROIC and ROIIC. He built this lens for his own buy, trim and sell decisions.

The same mistake shows up in sales. Pay before you know what the price expects, and you overpay. Name your price before the buyer has said what the problem costs, and you get discounted. Right things, wrong order. Bitter either way. 🐯

We fix that with the 8 Steps of the Repeatable Sale. The buyer names the cost of doing nothing (Step 4) before you talk investment (Step 6). You lead the conversation, and your price sits next to their number. 🌴

We share our investing process on The Investing Show, and our sales tools, AI skills and a community of founders in the **Sprint Club**: https://www.strategysprints.com

Ready to accelerate now? Book a Discovery Call: https://calendly.com/strategysprint/discovery-call

Happy hunting.
Simon & The Sprinters 🐬⚡️🐆

---

*Unofficial. Not affiliated with or endorsed by Michael Mauboussin, Dan Callahan or Morgan Stanley. Educational, not investment advice.*

## License

[Apache-2.0](./LICENSE) for our code and text. The papers belong to their authors.
