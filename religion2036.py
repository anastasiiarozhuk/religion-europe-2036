"""Religion in Ukraine in 2036: believing, belonging, practice.

Run:  python religion2036.py      (needs wvs_ukraine.csv in the same folder; no extra packages)
Writes to results/: results_by_wave.csv, results_by_cohort.csv, results_backcast.csv, results_forecast.csv
"""
import csv
import os

WAVES = [1996, 2006, 2011, 2020]
COHORTS = [("<=1945", 0, 1945), ("1946-60", 1946, 1960), ("1961-75", 1961, 1975),
           ("1976-90", 1976, 1990), ("1991+", 1991, 9999)]
MIN_N = 50  # smallest cohort cell used in a projection

# Each dimension: (variable, codes counted as "yes", codes kept in the denominator; None = everyone)
DIMENSIONS = {
    "believing": ("F063", {7, 8, 9, 10}, set(range(1, 11))),       # importance of God 7-10
    "belonging": ("F025", set(range(1, 10)), None),                # names a denomination
    "practice":  ("F028", {1, 2, 3}, set(range(1, 9))),            # attends monthly or more
}

# ASSUMPTIONS for population ageing (not an official demographic projection)
SURVIVAL_16Y = [(29, .97), (44, .92), (59, .80), (74, .55), (200, .20)]  # (max age, share surviving 16 years)
ENTRANT_FACTOR = 0.7  # size of the new 16-year cohort relative to today's 18-33 group


def load(path="wvs_ukraine.csv"):
    rows = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            year, age, born = int(r["S020"]), int(r["X003"]), int(r["X002"])
            r.update(year=year, age=age, born=born if born > 0 else year - age, w=float(r["S017"]))
            rows.append(r)
    return rows


def cohort_of(born):
    return next(name for name, lo, hi in COHORTS if lo <= born <= hi)


def share(rows, dim):
    """Weighted percentage and unweighted n."""
    var, yes, valid = DIMENSIONS[dim]
    kept = [r for r in rows if valid is None or int(r[var]) in valid]
    total = sum(r["w"] for r in kept)
    if not total:
        return None, 0
    return 100 * sum(r["w"] for r in kept if int(r[var]) in yes) / total, len(kept)


def cohort_replacement(rows, base_year, target_year, dim, entrant_factor=ENTRANT_FACTOR, min_n=MIN_N):
    """Each cohort keeps its base-wave level; only the population mix changes."""
    base = [r for r in rows if r["year"] == base_year]
    gap = target_year - base_year
    levels, last = {}, None
    for name, _, _ in COHORTS:
        value, n = share([r for r in base if cohort_of(r["born"]) == name], dim)
        if n >= min_n:
            last = value
        elif last is None:                # oldest cohort: nobody older to borrow from
            if n == 0:
                raise ValueError(f"oldest cohort is empty in {base_year}")
            last = value                  # use its own (noisy) value
            print(f"warning: oldest cohort has only n={n} in {base_year}")
        levels[name] = last          # small or empty cohort: reuse the next older one
    mix = {name: 0.0 for name, _, _ in COHORTS}
    for r in base:
        s16 = next(s for max_age, s in SURVIVAL_16Y if r["age"] <= max_age)
        mix[cohort_of(r["born"])] += r["w"] * s16 ** (gap / 16)
    entrants = entrant_factor * (gap / 16) * sum(r["w"] for r in base if r["age"] <= 33)
    youngest_born = target_year - 18
    new_cohort = cohort_of(youngest_born)
    mix[new_cohort] += entrants
    total = sum(mix.values())
    return sum(mix[c] * levels[c] for c in mix if mix[c]) / total


def linear_trend(history, target_year, dim, rows):
    xs = history
    ys = [share([r for r in rows if r["year"] == y], dim)[0] for y in xs]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return min(100, max(0, my + slope * (target_year - mx)))


def backcast(rows, dim):
    """Predict a known wave using only earlier waves."""
    out = []
    for target in (2011, 2020):
        history = [y for y in WAVES if y < target]
        actual = share([r for r in rows if r["year"] == target], dim)[0]
        predictions = {
            "cohort_replacement": cohort_replacement(rows, history[-1], target, dim),
            "no_change": share([r for r in rows if r["year"] == history[-1]], dim)[0],
            "linear_trend": linear_trend(history, target, dim, rows),
        }
        for method, p in predictions.items():
            out.append(dict(dimension=dim, target=target, base=history[-1], method=method,
                            predicted=round(p, 1), actual=round(actual, 1), error=round(p - actual, 1)))
    return out


def forecast(rows, dim, tests):
    """Central value = cohort replacement. Range = back-cast error scaled to a 16-year horizon
    (random-walk assumption: error grows with the square root of time)."""
    central = cohort_replacement(rows, 2020, 2036, dim)
    errs = [t for t in tests if t["dimension"] == dim and t["method"] == "cohort_replacement"]
    half = (sum(t["error"] ** 2 * 16 / (t["target"] - t["base"]) for t in errs) / len(errs)) ** 0.5
    sens = [cohort_replacement(rows, 2020, 2036, dim, f) for f in (0.5, 0.9)]
    mn = [cohort_replacement(rows, 2020, 2036, dim, min_n=m) for m in (30, 50, 100, 150)]
    return dict(dimension=dim, actual_2020=round(share([r for r in rows if r["year"] == 2020], dim)[0], 1),
                central_2036=round(central, 1), low=round(max(0, central - half), 1),
                high=round(min(100, central + half), 1),
                entrant_sensitivity=f"{min(sens):.1f}-{max(sens):.1f}",
                min_n_sensitivity=f"{min(mn):.1f}-{max(mn):.1f}",
                linear_trend_2036=round(linear_trend(WAVES, 2036, dim, rows), 1))


def save(name, table):
    os.makedirs("results", exist_ok=True)
    with open(os.path.join("results", name), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0]))
        w.writeheader()
        w.writerows(table)
    print(f"\n== {name}")
    print(" | ".join(table[0]))
    for row in table:
        print(" | ".join(str(v) for v in row.values()))


def main():
    rows = load()
    by_wave, by_cohort, tests = [], [], []
    for dim in DIMENSIONS:
        for year in WAVES:
            wave = [r for r in rows if r["year"] == year]
            value, n = share(wave, dim)
            by_wave.append(dict(dimension=dim, wave=year, percent=round(value, 1), n=n))
            for name, _, _ in COHORTS:
                value, n = share([r for r in wave if cohort_of(r["born"]) == name], dim)
                if n:
                    by_cohort.append(dict(dimension=dim, wave=year, cohort=name,
                                          percent=round(value, 1), n=n, small_sample=n < 100))
        tests += backcast(rows, dim)
    save("results_by_wave.csv", by_wave)
    save("results_by_cohort.csv", by_cohort)
    save("results_backcast.csv", tests)
    save("results_forecast.csv", [forecast(rows, d, tests) for d in DIMENSIONS])


if __name__ == "__main__":
    main()
