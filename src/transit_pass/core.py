"""Core: pass vs single tickets break-even (zero dependencies)."""
import math

DEMO = {"single_fare": 5.2, "pass_price": 230, "rides_per_week": 11, "weeks": 4, "pass_days": 30}
SCENARIOS = [2, 4, 6, 8, 10, 14]

def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    try:
        single = float(data["single_fare"]); price = float(data["pass_price"])
        rpw = float(data["rides_per_week"]); weeks = float(data.get("weeks", 4))
        pass_days = float(data.get("pass_days", 30))
    except (KeyError, TypeError, ValueError) as e:
        raise ValueError(f"missing/invalid numeric field: {e}") from e
    if single <= 0 or price <= 0 or rpw < 0 or weeks <= 0 or pass_days <= 0:
        raise ValueError("single_fare/pass_price/weeks/pass_days > 0, rides_per_week >= 0")
    rides = rpw * weeks
    payg = rides * single
    passes = math.ceil(weeks * 7 / pass_days)
    pass_cost = passes * price
    breakeven = math.ceil(price / single)
    savings = payg - pass_cost
    verdict = "pass" if savings > 0 else ("tie" if savings == 0 else "single tickets")
    items = []
    for r in SCENARIOS:
        c = r * weeks * single
        items.append({"name": f"{r}/wk", "value": round(c, 2),
                      "detail": f"{r} rides/week · pay-as-you-go {c:.2f} vs pass {pass_cost:.2f} · {'pass saves ' + format(c - pass_cost, '.2f') if c > pass_cost else 'singles save ' + format(pass_cost - c, '.2f')}"})
    summary = {
        "rides_total": f"{rides:.0f}", "pay_as_you_go": f"{payg:.2f}", "pass_cost": f"{pass_cost:.2f}",
        "breakeven_rides_per_pass": str(breakeven), "savings_with_pass": f"{savings:.2f}",
        "verdict": verdict,
        "cost_per_ride_pass": f"{pass_cost / rides:.2f}" if rides else "—",
    }
    headline = (f"{rides:.0f} rides · pay-as-you-go {payg:.2f} vs pass {pass_cost:.2f} · "
                f"break-even {breakeven} rides/pass · verdict: {verdict} (savings {savings:.2f})")
    return {"agent": "ara1842", "summary": summary, "items": items, "headline": headline}

def demo_analysis():
    return analyze(DEMO)

def demo_text():
    a = demo_analysis()
    lines = ["ARA 1842 — Public Transit Pass Calculator (demo, 2026-12-18)"]
    lines += [f"- {i['name']:<22} {i['detail']}" for i in a["items"]]
    lines.append(a["headline"])
    return "\n".join(lines) + "\n"

def chart_svg(a):
    mx = max([i["value"] for i in a["items"]] + [1])
    h = 70 + len(a["items"]) * 46
    rows = ""
    for idx, i in enumerate(a["items"]):
        y = 56 + idx * 46
        bw = max(4, 460 * i["value"] / mx)
        rows += (f'<text x="24" y="{y+22}" fill="#dbeafe" font-size="15">{i["name"]}</text>'
                 f'<rect x="230" y="{y}" width="{bw:.1f}" height="34" rx="9" fill="#facc15"/>'
                 f'<text x="{238+bw:.1f}" y="{y+22}" fill="#e8eef7" font-size="15">{i["value"]:.2f}</text>\n')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{h}" viewBox="0 0 760 {h}">'
            f'<rect width="760" height="{h}" fill="#070b14"/>'
            f'<text x="24" y="34" fill="#facc15" font-size="20" font-weight="bold">Pay-as-you-go per 4 weeks by rides/week</text>\n{rows}</svg>\n')
