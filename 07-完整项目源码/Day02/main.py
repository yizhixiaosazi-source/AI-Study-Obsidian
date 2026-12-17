from decimal import Decimal

def check_measurement(name, value, tolerance):
    v, t = Decimal(str(value)), Decimal(str(tolerance))
    if not v.is_finite() or not t.is_finite() or min(v, t) < 0:
        raise ValueError("非法测量数据")
    return {"name": name, "value": str(v), "tolerance": str(t),
            "margin": str(t-v), "passed": v <= t}

def check_batch(items):
    return [check_measurement(**item) for item in items]

def summarize(results):
    total = len(results)
    passed = sum(r["passed"] for r in results)
    return {"total": total, "passed": passed, "failed": total-passed,
            "pass_rate": passed/total if total else None,
            "overall_passed": bool(total) and passed == total}

def generate_report(results):
    lines = [f'{r["name"]}: {"合格" if r["passed"] else "不合格"}'
             for r in results]
    return "\n".join(lines + [str(summarize(results))])

if __name__ == "__main__":
    items = [{"name":"平面度","value":"0.021","tolerance":"0.025"},
             {"name":"圆度","value":"0.032","tolerance":"0.030"},
             {"name":"直线度","value":"0.015","tolerance":"0.020"}]
    results = check_batch(items)
    assert summarize(results)["passed"] == 2
    assert check_measurement("边界", "0.025", "0.025")["passed"]
    assert not summarize([])["overall_passed"]
    print(generate_report(results))
