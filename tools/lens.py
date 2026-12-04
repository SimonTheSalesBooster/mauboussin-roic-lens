#!/usr/bin/env python3
"""lens.py: the math behind the Mauboussin ROIC Lens skill.

Plain Python 3, no dependencies. Every formula here comes from Michael J.
Mauboussin and Dan Callahan's public papers (Counterpoint Global / Credit
Suisse) and Expectations Investing (Mauboussin & Rappaport). See
knowledge/VALUE_CREATION.md for the source of each one.

Subcommands
  roiic        ROIC, rolling ROIIC, reinvestment rate, implied growth
  value        value per share for one scenario (feeds the expected-value table)
  implied-cap  reverse DCF: how many years of value creation does the price imply?
  meroi        market-expected return on investment for a growth/ROIIC/CAP set
  fade-tv      terminal value with Holland's fade model
  pe-grid      warranted P/E by ROIC and growth (the treadmill table)
  base-rate    outside view on a sales-growth forecast, by company size
  implied-rho  permanent ROIC the price needs, with a +-1pt grid (use instead of implied CAP years)
  gap-return   expected abnormal return of a measured gap after the reliability shrink
  selftest     reproduces the worked numbers from the papers (run this first)

Every input is a decimal (0.12 = 12%). Money in any one currency, millions fine.
"""
import argparse
import sys

# --------------------------------------------------------------------------
# Core formulas
# --------------------------------------------------------------------------

def value_driver(nopat_next, g, r, k):
    """NOPAT x (1 - g/r) / (k - g): perpetual growth g at incremental return r."""
    return nopat_next * (1 - g / r) / (k - g)


def fade_terminal_value(nopat_next, r, k, g, f):
    """Holland fade model: steady state + moat value x persistence.

    f = 0 means perpetual value creation, f = 1 means none (pure NOPAT/k).
    """
    steady = nopat_next / k
    if f >= 1:
        return steady
    moat = value_driver(nopat_next, g, r, k) - steady
    return moat * (1 - f) * (k - g) / (1 + k - (1 - f) * (1 + g)) + steady


def explicit_value(nopat1, growth_path, r, k):
    """PV of FCF over the explicit years.

    NOPAT_1 = nopat1, NOPAT_{t+1} = NOPAT_t x (1 + growth_path[t]).
    Investment in year t funds next year's growth: I_t = NOPAT_t x g_{t+1} / r.
    Returns (pv_fcf, nopat_after_last_year).
    """
    pv, nop = 0.0, nopat1
    for t, g in enumerate(growth_path, start=1):
        inv = nop * g / r
        pv += (nop - inv) / (1 + k) ** t
        nop *= 1 + g
    return pv, nop


def firm_value(nopat1, growth_path, r, k, g_term, fade):
    n = len(growth_path)
    pv, nop_next = explicit_value(nopat1, growth_path, r, k)
    tv = fade_terminal_value(nop_next, r, k, g_term, fade)
    return pv + tv / (1 + k) ** n


def meroi(g, r, cap, k):
    """Rate x at which PV(capitalized NOPAT increments, at x) = PV(investments, at k)."""
    nop, invs = 100.0, []
    for t in range(1, cap + 1):
        inv = nop * g / r
        invs.append((t, inv))
        nop *= 1 + g
    pv_inv = sum(i / (1 + k) ** t for t, i in invs)

    def gap(x):
        return sum(i * r / x / (1 + x) ** t for t, i in invs) - pv_inv

    lo, hi = 1e-4, 5.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if (gap(lo) > 0) == (gap(mid) > 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def warranted_pe(roic, g, k, years=15):
    """P/E on next-year earnings, all equity, value creation for `years`, then steady state."""
    if abs(roic - k) < 1e-12:
        return 1 / k
    value = 0.0
    e = 1.0
    for t in range(1, years + 1):
        inv = e * g / roic
        value += (e - inv) / (1 + k) ** t
        e *= 1 + g
    value += e / k / (1 + k) ** years
    return value


def rolling_roiic(nopat, ic, window):
    """ROIIC over `window` years: (NOPAT_t - NOPAT_{t-w}) / (IC_{t-1} - IC_{t-1-w}).

    nopat and ic are equal-length lists, oldest first. IC is lagged one year.
    """
    out = []
    for t in range(window + 1, len(nopat)):
        d_nopat = nopat[t] - nopat[t - window]
        d_ic = ic[t - 1] - ic[t - 1 - window]
        out.append((t, d_nopat / d_ic if d_ic else float("nan")))
    return out


# Base Rate Book (Mauboussin, Callahan, Majd 2016), exhibit 4: distribution of
# 10-year real sales CAGR by starting sales ($M, inflation-adjusted), top 1,000
# global firms 1950-2015. Bins (%): <-25, -25..-20, ..., 40..45, >45.
BIN_EDGES = [-30, -25, -20, -15, -10, -5, 0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
DIST10 = [
    (325, "under $325M", 9.8, [0.0, 0.0, 0.2, 0.5, 0.7, 3.5, 16.7, 29.3, 20.4, 10.5, 6.2, 4.2, 2.7, 1.8, 1.1, 2.1]),
    (700, "$325-700M", 6.7, [0.0, 0.0, 0.1, 0.5, 1.6, 5.8, 24.3, 32.1, 14.9, 5.2, 2.5, 1.1, 0.7, 0.2, 0.1, 0.1]),
    (1250, "$700M-1.25B", 5.7, [0.2, 0.1, 0.2, 0.8, 2.2, 9.2, 31.9, 32.1, 14.8, 4.9, 2.0, 1.1, 0.3, 0.1, 0.0, 0.0]),
    (2000, "$1.25-2B", 5.1, [0.0, 0.1, 0.4, 0.7, 1.8, 9.8, 36.8, 31.2, 12.3, 4.0, 1.6, 0.7, 0.3, 0.1, 0.2, 0.1]),
    (3000, "$2-3B", 4.5, [0.0, 0.1, 0.1, 0.4, 2.6, 12.1, 40.0, 28.8, 9.8, 4.1, 1.1, 0.8, 0.1, 0.1, 0.1, 0.0]),
    (4500, "$3-4.5B", 4.1, [0.0, 0.0, 0.0, 0.8, 2.6, 15.0, 40.1, 28.1, 8.7, 3.2, 0.8, 0.4, 0.0, 0.0, 0.0, 0.0]),
    (7000, "$4.5-7B", 3.7, [0.0, 0.1, 0.1, 1.0, 4.1, 15.5, 40.8, 26.5, 7.7, 2.7, 0.8, 0.5, 0.2, 0.0, 0.0, 0.0]),
    (12000, "$7-12B", 3.2, [0.0, 0.1, 0.6, 1.0, 4.4, 18.5, 40.8, 25.1, 6.3, 2.1, 0.7, 0.3, 0.1, 0.0, 0.0, 0.0]),
    (25000, "$12-25B", 2.7, [0.0, 0.1, 0.5, 1.4, 5.7, 20.2, 41.7, 20.8, 6.3, 2.5, 0.6, 0.1, 0.1, 0.0, 0.0, 0.1]),
    (50000, "over $25B", 1.8, [0.1, 0.2, 0.8, 2.5, 9.0, 22.9, 37.1, 20.2, 5.8, 1.3, 0.2, 0.0, 0.0, 0.0, 0.0, 0.0]),
    (float("inf"), "over $50B", 1.1, [0.0, 0.3, 1.0, 3.1, 9.8, 26.9, 37.8, 17.2, 3.0, 0.9, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]),
]


def share_at_or_above(dist, g_pct):
    """Share of firms whose 10-yr CAGR was >= g_pct, interpolating inside 5-point bins."""
    total = sum(dist)
    above = 0.0
    for i, w in enumerate(dist):
        lo, hi = BIN_EDGES[i], BIN_EDGES[i + 1]
        if g_pct <= lo:
            above += w
        elif g_pct < hi:
            above += w * (hi - g_pct) / (hi - lo)
    return above / total



# --------------------------------------------------------------------------
# Expectations Investing, read through the market-implied-expectations
# literature (synthesis "Expectations Investing and the Literature on
# Market-Implied Expectations", Dec 2026). Two coordinates that behave:
# the implied PERMANENT return (linear in price, exists for every price)
# and the expected abnormal return from a measured gap (shrunk).
# --------------------------------------------------------------------------

def implied_rho(m_over_k, roic1, r, g_k, phi=0.55):
    """Implied permanent return on capital, two-component fade (synthesis eq. 14).
    m_over_k = market value of operations / invested capital; roic1 = current ROIC."""
    omega = phi * (1 + g_k)
    a = 1 + r - omega
    return r + (m_over_k - 1 - (roic1 - r) / a) / (1 / (r - g_k) - 1 / a)


def base_rate_rho(roic1, class_mean=0.10, beta=0.25):
    """Base-rate forecast of the permanent return: class mean + 25% of today's excess."""
    return class_mean + beta * (roic1 - class_mean)


def gap_return(gap, lam=0.85, kappa=0.11, varrho=0.96):
    """Expected abnormal return a year from a measured value-to-price gap (Prop. 3.9-3.10):
    (1 - varrho*lam) * kappa * gap. kappa = share of the measured gap that is real."""
    return (1 - varrho * lam) * kappa * gap


# Sector ROIC fade rates, US 1970-2024 ("The Neglected Value Driver", 2026).
FADE = {
    "staples": 0.10, "health": 0.18, "discretionary": 0.18, "tech": 0.20,
    "materials": 0.21, "industrials": 0.21, "communication": 0.22,
    "energy": 0.29, "utilities": 0.30, "average": 0.21,
}

# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def floats(s):
    return [float(x) for x in s.split(",") if x.strip()]


def cmd_roiic(a):
    nopat, ic = floats(a.nopat), floats(a.ic)
    if len(nopat) != len(ic):
        sys.exit("nopat and ic need the same number of years (oldest first)")
    print("Year  NOPAT      IC         ROIC(avg IC)")
    for t in range(len(nopat)):
        avg_ic = (ic[t] + ic[t - 1]) / 2 if t else ic[t]
        print(f"{t:>4}  {nopat[t]:>9.1f}  {ic[t]:>9.1f}  {nopat[t] / avg_ic:>8.1%}")
    for w in (1, 3, 5):
        rows = rolling_roiic(nopat, ic, w)
        if rows:
            print(f"ROIIC {w}y: " + ", ".join(f"yr{t} {v:.1%}" for t, v in rows))
        else:
            print(f"ROIIC {w}y: needs {w + 2} years of data, you gave {len(nopat)}")
    w = min(3, len(nopat) - 2)
    if w >= 1:
        d_ic = ic[-2] - ic[-2 - w]
        if abs(d_ic) < 0.05 * abs(ic[-2 - w]) or d_ic <= 0:
            print("WARNING: invested capital barely grew (or shrank) over the window. ROIIC is not meaningful here:")
            print("  growth is coming from pricing, mix or operating leverage, not new capital. Judge it with")
            print("  incremental margins, pricing power and the moat instead, and use meroi/implied-cap for value.")
    if len(nopat) >= 2:
        inv = ic[-1] - ic[-2]
        rr = inv / nopat[-1]
        w = min(3, len(nopat) - 2)
        last = rolling_roiic(nopat, ic, w)
        if last:
            ro = last[-1][1]
            print(f"Reinvestment rate (last yr) {rr:.1%} x ROIIC {w}y {ro:.1%} = implied growth {rr * ro:.1%}")
    print("Reminder: ROIIC is not an economic return; never compare it straight to WACC. Use meroi.")


def cmd_implied_cap(a):
    consensus = floats(a.growth)
    target = a.price * a.shares + a.net_debt - a.excess_cash
    k, r = a.k, a.roiic
    last = None
    for n in range(len(consensus), a.max_years + 1):
        path = consensus + [a.ext_growth] * (n - len(consensus))
        v = firm_value(a.nopat1, path, r, k, a.g_term, a.fade)
        if last is not None and (last - target) * (v - target) <= 0:
            print(f"Market-implied CAP ~ {n} years (value {v:,.0f} vs target EV {target:,.0f})")
            break
        if n == len(consensus) and v >= target:
            print(f"Price is covered within the consensus years alone ({n} yrs): value {v:,.0f} vs EV {target:,.0f}")
            break
        last = v
    else:
        print(f"Not reached in {a.max_years} years. At these inputs the value levels off below the price:")
        print("  the price needs faster growth, a higher ROIIC, or a slower fade than you assumed.")
        print("  Try a higher --ext-growth, --roiic or a lower --fade to see which one the price is betting on.")
    steady = a.nopat1 / k
    print(f"Steady-state value (NOPAT/k) {steady:,.0f} = {steady / target:.0%} of EV; PVGO share {1 - steady / target:.0%}")
    print(f"Commodity P/E at k={k:.1%}: {1 / k:.1f}x")


def cmd_value(a):
    path = floats(a.growth)
    path = path + [a.ext_growth] * max(0, a.years - len(path))
    ev = firm_value(a.nopat1, path, a.roiic, a.k, a.g_term, a.fade)
    eq = ev - a.net_debt + a.excess_cash
    print(f"Scenario value: EV {ev:,.0f} | equity {eq:,.0f} | per share {eq / a.shares:,.2f}")
    print(f"  ({len(path)} explicit years, ROIIC {a.roiic:.1%}, k {a.k:.1%}, fade {a.fade}, terminal g {a.g_term:.1%})")


def cmd_meroi(a):
    print(f"MEROI {meroi(a.growth, a.roiic, a.cap, a.k):.1%} (growth {a.growth:.1%}, ROIIC {a.roiic:.1%}, CAP {a.cap}y, k {a.k:.1%})")


def cmd_fade_tv(a):
    try:
        f = float(a.fade)
    except ValueError:
        if a.fade not in FADE:
            sys.exit("fade must be a number or one of: " + ", ".join(FADE))
        f = FADE[a.fade]
    tv = fade_terminal_value(a.nopat_next, a.roiic, a.k, a.g, f)
    print(f"Terminal value {tv:,.1f} (steady state {a.nopat_next / a.k:,.1f}, fade {f})")


def cmd_pe_grid(a):
    roics = floats(a.roic)
    growths = floats(a.growth)
    print("growth \\ ROIC  " + "  ".join(f"{x:>6.0%}" for x in roics))
    for g in growths:
        row = []
        for ro in roics:
            pe = warranted_pe(ro, g, a.k, a.years)
            row.append("    NM" if pe <= 0 else f"{pe:>5.1f}x")
        print(f"{g:>12.0%}   " + "  ".join(row))


def cmd_base_rate(a):
    for cap, label, med, dist in DIST10:
        if a.sales < cap:
            break
    print(f"Starting sales ${a.sales:,.0f}M -> size class {label} (Base Rate Book 2016, real growth)")
    print(f"Median 10-yr real sales CAGR for this class: {med:.1f}%")
    if a.growth is not None:
        g = a.growth * 100
        share = share_at_or_above(dist, g)
        print(f"Your 10-yr forecast {g:.1f}%: {share:.1%} of firms this size did at least that well "
              f"(percentile ~{(1 - share) * 100:.0f})")
        if share < 0.10:
            print("Top-decile forecast: the evidence for it has to be specific and strong.")
    print("Real (inflation-adjusted) growth: compare with your nominal forecast minus expected inflation.")
    print("Sales growth persistence is weak (3-yr correlation ~0.16). Start from the base rate, then adjust.")


def cmd_implied_rho(a):
    rows = []
    for dr in (-0.01, 0.0, 0.01):
        rows.append([implied_rho(a.m_over_k, a.roic, a.k + dr, a.g + dg, a.phi) for dg in (-0.01, 0.0, 0.01)])
    base = base_rate_rho(a.roic, a.class_mean)
    mid = rows[1][1]
    print(f"Price needs a PERMANENT return on capital of {mid:.1%} (k {a.k:.1%}, long-run growth {a.g:.1%})")
    print(f"Today's ROIC {a.roic:.1%} | base-rate permanent return {base:.1%} (class mean {a.class_mean:.0%} + 25% of the excess)")
    print("Grid, rows k -1/0/+1 pt, columns growth -1/0/+1 pt:")
    for dr, row in zip((-1, 0, 1), rows):
        print(f"  k{dr:+d}: " + "  ".join(f"{x:6.1%}" for x in row))
    print("It is market value / capital in units of return. 'Permanent' is an assumption five years of data cannot check.")
    print("Above the base rate does NOT mean sell: markets have underpaid persistent profitability (Novy-Marx 2013).")


def cmd_gap_return(a):
    print(f"Measured gap {a.gap:+.0%}: expected abnormal return per year")
    for kap in (0.03, 0.11, 0.25):
        print(f"  share real {kap:.2f}: " + "  ".join(f"lambda {l}: {gap_return(a.gap, l, kap):+.1%}" for l in (0.8, 0.9)))
    print(f"If the market fully agrees with you in H={a.h} years: about {a.gap / a.h:+.1%} a year (gap / H), before the shrink.")
    print("Only a dated event that makes the market revise turns the gap into return. Name it and give it a probability.")


def cmd_selftest(_a):
    ok = True

    def check(name, got, want, tol=0.15):
        nonlocal ok
        good = abs(got - want) <= tol
        ok &= good
        print(f"{'PASS' if good else 'FAIL'}  {name}: got {got:.1f}, paper {want}")

    # The Neglected Value Driver (2026): r 15%, k 7%, g 2.5%, NOPAT_next 102.5
    for f, want in [(0.0, 1898.1), (0.1, 1583.4), (0.2, 1526.8), (0.3, 1503.1), (1.0, 1464.3)]:
        check(f"fade TV f={f}", fade_terminal_value(102.5, 0.15, 0.07, 0.025, f), want)
    # MEROI paper (2021): NOPAT 100, growth 8%, ROIIC 25%, k 7%, CAP 10 -> value 2230.8
    check("MEROI example value", firm_value(100, [0.08] * 10, 0.25, 0.07, 0.0, 1.0), 2230.8)
    for r, want in [(0.05, 5.4), (0.07, 7.0), (0.15, 11.8), (0.25, 16.2), (0.50, 24.0)]:
        check(f"MEROI CAP10 ROIIC {r:.0%}", meroi(0.08, r, 10, 0.07) * 100, want, tol=0.1)
    # Base Rate Book: 18.1% of sub-$325M firms grew 20%+ a year for 10 years
    check("base rate: share >=20%, under $325M", share_at_or_above(DIST10[0][3], 20) * 100, 18.1, tol=0.15)
    # Known-bad must fail: a 0.0 fade must NOT equal the no-moat value
    bad = abs(fade_terminal_value(102.5, 0.15, 0.07, 0.025, 0.0) - 1464.3) < 1
    print(f"{'FAIL' if bad else 'PASS'}  known-bad guard: perpetual moat differs from no moat")
    ok &= not bad
    # P/E treadmill: at ROIC = k, P/E = 1/k at any growth
    check("treadmill P/E (ROIC=k=8%, g=10%)", warranted_pe(0.08, 0.10, 0.08), 12.5)
    # What Does a P/E Multiple Mean? (2014): k 8%, 15-year value creation period
    for ro, g, want in [(0.04, 0.04, 7.1), (0.16, 0.04, 15.2), (0.24, 0.06, 18.6), (0.16, 0.08, 19.4), (0.24, 0.10, 25.7)]:
        check(f"P/E grid ROIC {ro:.0%} g {g:.0%}", warranted_pe(ro, g, 0.08), want, tol=0.06)
    # Expectations synthesis (Dec 2026), Example 3.1/3.3: M0 1796, K0 667, ROIC 15%, r 8%, gK 4%, phi 0.55 -> 14.8%
    check("implied permanent return, r 8%", implied_rho(1796 / 667, 0.15, 0.08, 0.04) * 100, 14.8)
    check("implied permanent return, r 7%", implied_rho(1796 / 667, 0.15, 0.07, 0.04) * 100, 11.9)
    check("implied permanent return, r 9%", implied_rho(1796 / 667, 0.15, 0.09, 0.04) * 100, 17.7)
    check("base-rate permanent return", base_rate_rho(0.15) * 100, 11.25, tol=0.01)
    # Prop 3.9: gap 20% halving every 2 yrs (lambda 0.71), varrho 0.96 -> ~6.4%/yr when all of it is real
    check("gap 20%, halves in 2 yrs", gap_return(0.20, 0.71, 1.0) * 100, 6.4)
    # Known-bad: a fully real gap that never closes must not return the whole gap a year
    bad = gap_return(0.20, 1.0, 1.0) > 0.05
    print(f"{'FAIL' if bad else 'PASS'}  known-bad guard: a gap that never closes pays only ~yield x gap")
    ok &= not bad
    print("ALL PASS" if ok else "SOME CHECKS FAILED")
    return 0 if ok else 1


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("roiic")
    s.add_argument("--nopat", required=True, help="NOPAT by year, oldest first, comma-separated")
    s.add_argument("--ic", required=True, help="invested capital by year, same years")
    s.set_defaults(fn=cmd_roiic)

    s = sub.add_parser("implied-cap")
    s.add_argument("--price", type=float, required=True)
    s.add_argument("--shares", type=float, required=True, help="diluted shares (same units as money)")
    s.add_argument("--net-debt", type=float, default=0.0, help="debt + leases (+ underfunded pension)")
    s.add_argument("--excess-cash", type=float, default=0.0, help="cash above ~2%% of sales")
    s.add_argument("--nopat1", type=float, required=True, help="next year's NOPAT")
    s.add_argument("--growth", required=True, help="consensus NOPAT growth for the next years, e.g. 0.14,0.12,0.11")
    s.add_argument("--ext-growth", type=float, required=True, help="growth assumed after the consensus years")
    s.add_argument("--roiic", type=float, required=True, help="incremental return on new investment")
    s.add_argument("--k", type=float, required=True, help="cost of capital")
    s.add_argument("--g-term", type=float, default=0.025, help="terminal growth (~expected inflation)")
    s.add_argument("--fade", type=float, default=0.20, help="sector fade rate (staples 0.10 .. utilities 0.30)")
    s.add_argument("--max-years", type=int, default=60)
    s.set_defaults(fn=cmd_implied_cap)

    s = sub.add_parser("value", help="value per share for one scenario")
    s.add_argument("--shares", type=float, required=True)
    s.add_argument("--net-debt", type=float, default=0.0)
    s.add_argument("--excess-cash", type=float, default=0.0)
    s.add_argument("--nopat1", type=float, required=True)
    s.add_argument("--growth", required=True, help="NOPAT growth path, e.g. 0.10,0.09,0.08")
    s.add_argument("--ext-growth", type=float, default=0.0, help="growth after the path, until --years")
    s.add_argument("--years", type=int, default=0, help="total explicit years (pads with --ext-growth)")
    s.add_argument("--roiic", type=float, required=True)
    s.add_argument("--k", type=float, required=True)
    s.add_argument("--g-term", type=float, default=0.025)
    s.add_argument("--fade", type=float, default=0.20)
    s.set_defaults(fn=cmd_value)

    s = sub.add_parser("meroi")
    s.add_argument("--growth", type=float, required=True)
    s.add_argument("--roiic", type=float, required=True)
    s.add_argument("--cap", type=int, required=True)
    s.add_argument("--k", type=float, required=True)
    s.set_defaults(fn=cmd_meroi)

    s = sub.add_parser("fade-tv")
    s.add_argument("--nopat-next", type=float, required=True)
    s.add_argument("--roiic", type=float, required=True)
    s.add_argument("--k", type=float, required=True)
    s.add_argument("--g", type=float, default=0.025)
    s.add_argument("--fade", default="0.2", help="number, or a sector: " + ", ".join(FADE))
    s.set_defaults(fn=cmd_fade_tv)

    s = sub.add_parser("pe-grid")
    s.add_argument("--k", type=float, default=0.08)
    s.add_argument("--roic", default="0.04,0.08,0.16,0.24")
    s.add_argument("--growth", default="0.04,0.06,0.08,0.10")
    s.add_argument("--years", type=int, default=15)
    s.set_defaults(fn=cmd_pe_grid)

    s = sub.add_parser("base-rate")
    s.add_argument("--sales", type=float, required=True, help="starting annual sales, $M")
    s.add_argument("--growth", type=float, help="your 10-yr sales CAGR forecast")
    s.set_defaults(fn=cmd_base_rate)

    s = sub.add_parser("implied-rho", help="permanent ROIC the price needs (better than implied CAP years)")
    s.add_argument("--m-over-k", type=float, required=True, help="EV of operations / invested capital")
    s.add_argument("--roic", type=float, required=True, help="current ROIC")
    s.add_argument("--k", type=float, default=0.08)
    s.add_argument("--g", type=float, default=0.04, help="long-run growth of capital")
    s.add_argument("--phi", type=float, default=0.55, help="persistence of the transitory part")
    s.add_argument("--class-mean", type=float, default=0.10)
    s.set_defaults(fn=cmd_implied_rho)

    s = sub.add_parser("gap-return", help="what a measured gap is worth per year after the shrink")
    s.add_argument("--gap", type=float, required=True, help="log(value/price), e.g. 0.30")
    s.add_argument("--h", type=float, default=3, help="years until the market agrees")
    s.set_defaults(fn=cmd_gap_return)

    s = sub.add_parser("selftest")
    s.set_defaults(fn=cmd_selftest)

    a = p.parse_args()
    rc = a.fn(a)
    sys.exit(rc or 0)


if __name__ == "__main__":
    main()
