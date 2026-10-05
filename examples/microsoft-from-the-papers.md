# Example: Microsoft, through Mauboussin's own numbers

Every figure below is from Mauboussin and Callahan's papers, not from us. It shows how the lens reads one company. Use it to calibrate your own runs.

## Step 1. Which ROIC?

Microsoft fiscal 2022, four honest answers to four different questions ("Return on Invested Capital", 2022):

| Method | ROIC | Question it answers |
|---|---|---|
| Exclude acquired goodwill and intangibles, no intangible adjustment | 94% | Organic ROIC |
| Include goodwill and intangibles, no adjustment | 49% | ROIC as reported |
| Exclude goodwill, capitalize internal intangibles | 48% | Organic ROIC after intangible investment |
| Include goodwill, capitalize internal intangibles | 34% | Full economic ROIC |

Capitalizing intangibles ("ROIC and Intangible Assets", 2022): intangible investment about $41bn, amortization about $31bn. NOPAT goes from $70bn to $80bn (+14%), invested capital from $165bn to $260bn (+58%), ROIC from 49% to 34%. Same free cash flow. Including all $105bn of cash would have cut the as-reported 49% to 29%: that's why excess cash comes out.

**Lens takeaway:** pick one definition for your whole portfolio and say which question you are answering.

## Step 2. Where the money goes

Incremental investment per $1 of sales change, five years to fiscal 2025 ("Capital Allocation", 2025): M&A 77.7%, intangibles 35.3%, fixed capital 107.9%, working capital -11.3%. Capex roughly tripled from fiscal 2022 to 2025 to build Azure capacity. A capital allocation inflection like that is exactly what step 6 is meant to catch: the ROIIC on that new layer decides the next decade.

## Step 3. What the price expected

- **2003, with hindsight** ("Market-Expected Return on Investment", 2021): plugging Microsoft's actual results (fiscal 2004 to 2020) into a DCF at a 9.5% cost of equity, its new investments earned a MEROI of 27.1% as reported, 18.1% after capitalizing intangibles. Yet the hindsight value was $28.56 a share against a price of $26.15: the market had already priced most of that excellence in. A great business is not automatically a great stock.
- **March 2026, about $370 a share** ("The Neglected Value Driver", 2026): consensus drivers, then about 11% NOPAT growth, 2.5% terminal growth, a 0.20 tech fade and ROIIC near 17% give a **market-implied competitive advantage period of about 17-18 years**. Sales growth is the turbo trigger.

**Lens takeaway:** the question is not "is Microsoft great?" (yes, priced). It is "will Microsoft earn above its cost of capital for more or fewer than ~17 years, and will Azure's new capital earn more or less than ~17%?"

## Try it yourself

```bash
python3 tools/lens.py fade-tv --nopat-next 102.5 --roiic 0.15 --k 0.07 --fade tech
python3 tools/lens.py meroi --growth 0.08 --roiic 0.25 --cap 10 --k 0.07     # 16.2%, the paper's example
python3 tools/lens.py pe-grid --k 0.08                                         # the treadmill table
```
