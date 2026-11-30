# Ireland life expectancy: the gap between women and men, 1871 to 2016

![chart](life_expectancy_gap_chart.png)

**Independent learning exercise** on public data (CSO PxStat table VSA30, period life expectancy from census-period life tables). Not employer work, no personal data.

## Question
Women live longer than men in Ireland today. Has that always been so, and is the gap growing?

## Findings
- At birth, women's life expectancy was ahead by only 0.1 to 1.3 years from 1871 to 1926 (0.3 years in 1901).
- The gap widened to a peak of **5.7 years in 1986** (women 76.7, men 71.0) and has narrowed since, to **3.8 years in 2016** (women 83.4, men 79.6).
- At age 65 the pattern is similar. The gap peaked at 3.7 years in 1991 and was 2.7 years in 2016.
- Men's life expectancy at 65 did not improve between 1926 and 1986 (12.8 to 12.6 years), while women's rose from 13.4 to 16.2. Since 1986 men's has risen from 12.6 to 18.3 years in 2016.

## Validation
The script checks that every table year has both sexes, no gaps (22 time points, 1871 to 2016). Figures in this README are read straight from the table; the gaps are computed as female minus male and rounded to one decimal.

## Limits
- The table has 22 points at uneven intervals (census years and a few others), so the lines join points that are 5 to 40 years apart. The exact peak year is the highest point in the table, not a measured turning point.
- Period life expectancy describes mortality in that period, not the lifespan of a birth cohort.
- Methods for the older life tables may differ from the recent ones. I did not verify that, so early-century values need care.
- The data does not say why the gap opened or narrowed. No causal claim.

## Files
`life_expectancy_gap.py` (downloads the table and rebuilds everything), `life_expectancy_gap.csv` (life expectancy by sex and the gap, at birth and at 65), chart, `theme.py`.
