"""Draw charts from results/*.csv. Run religion2036.py first. Needs matplotlib."""
import csv
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DIMS = ["believing", "belonging", "practice"]


def read(name):
    with open(os.path.join("results", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def finish(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join("charts", name), dpi=150)
    plt.close(fig)


os.makedirs("charts", exist_ok=True)
waves, cohorts = read("results_by_wave.csv"), read("results_by_cohort.csv")
tests, forecast = read("results_backcast.csv"), read("results_forecast.csv")

fig, axes = plt.subplots(1, 3, figsize=(12, 4), sharey=True)
for ax, dim, f in zip(axes, DIMS, forecast):
    rows = [r for r in waves if r["dimension"] == dim]
    x, y = [int(r["wave"]) for r in rows], [float(r["percent"]) for r in rows]
    c, lo, hi = float(f["central_2036"]), float(f["low"]), float(f["high"])
    ax.plot(x, y, "o-", label="survey")
    ax.plot([2020, 2036], [y[-1], c], "o--", color="C1", label="forecast")
    ax.fill_between([2020, 2036], [y[-1], lo], [y[-1], hi], color="C1", alpha=.2, label="range")
    ax.set_title(f"{dim}: 2036 = {c:.0f}% ({lo:.0f}-{hi:.0f})")
    ax.set_ylim(0, 100)
    ax.set_xticks(x + [2036])
    ax.tick_params(axis="x", rotation=45)
axes[0].set_ylabel("% of adults")
axes[0].legend(loc="lower left")
finish(fig, "forecast.png")

fig, axes = plt.subplots(1, 3, figsize=(12, 4), sharey=True)
for ax, dim in zip(axes, DIMS):
    for name in ["<=1945", "1946-60", "1961-75", "1976-90", "1991+"]:
        rows = [r for r in cohorts if r["dimension"] == dim and r["cohort"] == name]
        ax.plot([int(r["wave"]) for r in rows], [float(r["percent"]) for r in rows], "o-", label=name)
    ax.set_title(dim)
    ax.set_ylim(0, 100)
    ax.set_xticks([1996, 2006, 2011, 2020])
    ax.tick_params(axis="x", rotation=45)
axes[0].set_ylabel("% of adults")
axes[2].legend(title="born", fontsize=8)
finish(fig, "cohorts.png")

fig, axes = plt.subplots(1, 3, figsize=(12, 4), sharey=True)
for ax, dim in zip(axes, DIMS):
    rows = [r for r in waves if r["dimension"] == dim]
    ax.plot([int(r["wave"]) for r in rows], [float(r["percent"]) for r in rows], "ko-", label="actual")
    for method, marker in [("cohort_replacement", "s"), ("no_change", "^"), ("linear_trend", "x")]:
        p = [r for r in tests if r["dimension"] == dim and r["method"] == method]
        ax.scatter([int(r["target"]) for r in p], [float(r["predicted"]) for r in p], marker=marker, label=method)
    ax.set_title(f"back-cast: {dim}")
    ax.set_ylim(0, 100)
    ax.set_xticks([1996, 2006, 2011, 2020])
    ax.tick_params(axis="x", rotation=45)
axes[0].set_ylabel("% of adults")
axes[0].legend(loc="lower left", fontsize=8)
finish(fig, "backcast.png")
