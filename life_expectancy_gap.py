"""Female-male life expectancy gap in Ireland, 1871-2016 (CSO PxStat VSA30, census-period life tables).
Independent learning exercise on public data. Run: python life_expectancy_gap.py (pandas, matplotlib, theme.py)."""
import os, urllib.request, pandas as pd, theme as T
API = "https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/%s/CSV/1.0/en"
if not os.path.exists("VSA30.csv"): urllib.request.urlretrieve(API % "VSA30", "VSA30.csv")
d = pd.read_csv("VSA30.csv", encoding="utf-8-sig")
out = {}
for age in ("Birth", "65 years"):
    p = d[d.Age == age].pivot_table(index="Year", columns="Sex", values="VALUE")
    p["gap"] = (p.Female - p.Male).round(1); out[age] = p
    # check: every table year has both sexes and no gaps
    assert p.notna().all().all() and len(p) == 22
b, a65 = out["Birth"], out["65 years"]
pd.concat({"birth": b, "age65": a65}, axis=1).round(1).to_csv("life_expectancy_gap.csv")
pk = b.gap.idxmax(); print("peak gap at birth:", pk, b.gap.max(), "| 2016:", b.gap.iloc[-1], "| 1901:", b.gap.loc[1901])
print("age 65 peak:", a65.gap.idxmax(), a65.gap.max(), "| 2016:", a65.gap.iloc[-1])
print("male LE at 65, 1926 vs 1986:", a65.Male.loc[1926], a65.Male.loc[1986], "| female:", a65.Female.loc[1926], a65.Female.loc[1986])
f = T.fig(); T.header(f, "Project 14  |  CSO life tables, 1871 to 2016", "The women's life expectancy lead peaked in 1986")
ax = f.add_axes([.07, .14, .56, .62])
ax.plot(b.index, b.gap, color=T.HI, lw=4, marker="o", ms=5); ax.plot(a65.index, a65.gap, color=T.ACC, lw=4, marker="o", ms=5)
ax.text(1871, b.gap.iloc[0] + .35, "At birth", color=T.HI, fontsize=14, fontweight="bold"); ax.text(1996, 2.0, "At age 65", color=T.ACC, fontsize=14, fontweight="bold")
ax.text(pk - 6, b.gap.max() + .35, f"{b.gap.max():.1f} yrs ({pk})", color=T.HI, fontsize=14, fontweight="bold", ha="right")
ax.text(2016, b.gap.iloc[-1] + .5, f"{b.gap.iloc[-1]:.1f}", color=T.HI, fontsize=14, fontweight="bold", ha="center")
ax.set_ylim(-0.5, 6.8); ax.set_xlim(1865, 2025); ax.set_xticks([1871, 1911, 1951, 1991]); ax.set_yticks([0, 2, 4, 6]); ax.set_yticklabels(["0", "2 yrs", "4 yrs", "6 yrs"]); ax.grid(axis="x", visible=False)
ax.set_title("Women minus men, life expectancy (years)", color=T.TXT, fontsize=14, loc="left")
T.big(f, .68, .80, f"{b.gap.max():.1f} to {b.gap.iloc[-1]:.1f}", f"years: gap at birth, {pk} to 2016", T.HI, w=24)
T.big(f, .68, .46, f"{a65.Male.loc[1926]:.1f} to {a65.Male.loc[1986]:.1f}", "years: men's life expectancy at\n65, 1926 to 1986 (no gain)", T.ACC, w=24)
T.footer(f, "Source: CSO table VSA30, period life expectancy, census-period life tables (22 points).")
f.savefig("life_expectancy_gap_chart.png", dpi=150); f.savefig("/downloads/theme/p14_post.png")
