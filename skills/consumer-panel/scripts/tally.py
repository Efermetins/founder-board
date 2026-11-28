#!/usr/bin/env python3
"""Tally a Consumer Panel run.

Usage:
    python3 tally.py panel.json

panel.json is a list of buyer objects, one per simulated buyer:
{
  "id": 1,
  "segment": "Students",
  "intent": "definitely" | "probably" | "maybe" | "probably_not" | "definitely_not",
  "reason": "why, in the buyer's own words",
  "objection": "short objection category, e.g. 'price', 'trust', 'habit'",
  "flip": "what would change their answer",
  "price": {"too_cheap": 20, "bargain": 40, "expensive": 80, "too_expensive": 120}
}

Only the standard library is used. Prints a Markdown report.
"""
import json
import sys
from collections import Counter, defaultdict

INTENTS = ["definitely", "probably", "maybe", "probably_not", "definitely_not"]
LABELS = {
    "definitely": "Definitely buy",
    "probably": "Probably buy",
    "maybe": "Maybe",
    "probably_not": "Probably not",
    "definitely_not": "Definitely not",
}
# Rule-of-thumb calibration used in concept testing: stated intent overstates
# real behaviour, so only part of each "yes" box is counted.
WEIGHTS = {"definitely": 0.75, "probably": 0.25}


def pct(n, d):
    return f"{(100.0 * n / d):.0f}%" if d else "–"


def calibrated(counter, total):
    if not total:
        return 0.0
    return sum(counter[k] * w for k, w in WEIGHTS.items()) / total


def crossing(prices, f, g):
    """First price where curve f crosses curve g (linear interpolation)."""
    prev = None
    for p in prices:
        d = f(p) - g(p)
        if prev is not None:
            p0, d0 = prev
            if d0 == 0:
                return p0
            if (d0 < 0) != (d < 0) or d == 0:
                if d == d0:
                    return p
                return p0 + (p - p0) * (0 - d0) / (d - d0)
        prev = (p, d)
    return None


def van_westendorp(rows):
    pts = [r["price"] for r in rows if isinstance(r.get("price"), dict)]
    keys = ["too_cheap", "bargain", "expensive", "too_expensive"]
    pts = [p for p in pts if all(isinstance(p.get(k), (int, float)) for k in keys)]
    if len(pts) < 5:
        return None
    n = len(pts)
    vals = sorted({float(p[k]) for p in pts for k in keys})
    lo, hi = vals[0], vals[-1]
    steps = 400
    grid = [lo + (hi - lo) * i / steps for i in range(steps + 1)]

    def share(key, cmp):
        return lambda x: sum(1 for p in pts if cmp(p[key], x)) / n

    too_cheap = share("too_cheap", lambda v, x: v >= x)      # falls as price rises
    cheap = share("bargain", lambda v, x: v >= x)            # falls as price rises
    expensive = share("expensive", lambda v, x: v <= x)      # rises as price rises
    too_exp = share("too_expensive", lambda v, x: v <= x)    # rises as price rises
    not_cheap = lambda x: 1 - cheap(x)
    not_exp = lambda x: 1 - expensive(x)

    med = lambda k: sorted(float(p[k]) for p in pts)[n // 2]
    return {
        "n": n,
        "pmc": crossing(grid, too_cheap, not_cheap),
        "pme": crossing(grid, too_exp, not_exp),
        "opp": crossing(grid, too_cheap, too_exp),
        "ipp": crossing(grid, cheap, expensive),
        "medians": {k: med(k) for k in keys},
    }


def fmt(x):
    if x is None:
        return "–"
    return f"{x:,.0f}" if abs(x) >= 10 else f"{x:,.2f}"


def main(path):
    with open(path, encoding="utf-8") as fh:
        rows = json.load(fh)
    total = len(rows)
    if not total:
        print("No buyers in file.")
        return

    bad = [r.get("id") for r in rows if r.get("intent") not in INTENTS]
    if bad:
        print(f"> ⚠️ {len(bad)} buyer(s) have an unknown intent and are ignored: {bad[:10]}\n")
    rows = [r for r in rows if r.get("intent") in INTENTS]
    total = len(rows)

    overall = Counter(r["intent"] for r in rows)
    print(f"## Panel results — {total} buyers\n")
    print("| Answer | Buyers | Share |\n|---|---|---|")
    for k in INTENTS:
        print(f"| {LABELS[k]} | {overall[k]} | {pct(overall[k], total)} |")
    top2 = overall["definitely"] + overall["probably"]
    print(f"\n- **Said yes (definitely + probably):** {top2} / {total} = {pct(top2, total)}")
    print(f"- **Calibrated buy rate:** {100 * calibrated(overall, total):.0f}% "
          f"(definitely × 0.75 + probably × 0.25; stated intent overstates real buying)\n")

    seg = defaultdict(list)
    for r in rows:
        seg[r.get("segment", "Unknown")].append(r)
    print("### By segment\n")
    print("| Segment | Buyers | Said yes | Calibrated buy rate | Top objection |\n|---|---|---|---|---|")
    for name, rs in sorted(seg.items(), key=lambda kv: -calibrated(Counter(r["intent"] for r in kv[1]), len(kv[1]))):
        c = Counter(r["intent"] for r in rs)
        objs = Counter((r.get("objection") or "").strip().lower() for r in rs
                       if r["intent"] not in ("definitely",) and r.get("objection"))
        top_obj = objs.most_common(1)[0][0] if objs else "–"
        print(f"| {name} | {len(rs)} | {pct(c['definitely'] + c['probably'], len(rs))} | "
              f"{100 * calibrated(c, len(rs)):.0f}% | {top_obj} |")

    no_rows = [r for r in rows if r["intent"] in ("maybe", "probably_not", "definitely_not")]
    objs = Counter((r.get("objection") or "other").strip().lower() for r in no_rows)
    print(f"\n### Why people pass ({len(no_rows)} buyers said maybe or no)\n")
    print("| Objection | Buyers | Share of non-buyers |\n|---|---|---|")
    for o, n in objs.most_common(8):
        print(f"| {o} | {n} | {pct(n, len(no_rows))} |")

    vw = van_westendorp(rows)
    print("\n### Price (Van Westendorp)\n")
    if vw:
        m = vw["medians"]
        print(f"Based on {vw['n']} buyers who answered all four price questions.\n")
        print("| Measure | Price |\n|---|---|")
        print(f"| Acceptable range (low end, PMC) | {fmt(vw['pmc'])} |")
        print(f"| Optimal price point (OPP) | {fmt(vw['opp'])} |")
        print(f"| Indifference price point (IPP) | {fmt(vw['ipp'])} |")
        print(f"| Acceptable range (high end, PME) | {fmt(vw['pme'])} |")
        print(f"\nMedian answers — too cheap: {fmt(m['too_cheap'])}, bargain: {fmt(m['bargain'])}, "
              f"getting expensive: {fmt(m['expensive'])}, too expensive: {fmt(m['too_expensive'])}")
    else:
        print("Not enough complete price answers (need at least 5).")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1])
