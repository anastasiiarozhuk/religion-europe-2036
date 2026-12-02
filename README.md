# Religion in Ukraine in 2036

## Run
Put `wvs_ukraine.csv` (see Data below) next to `religion2036.py`, then run `python religion2036.py`. Standard library only.
Do not publish the data file: WVS terms do not allow redistribution.

## Definitions (weighted by S017)
- Believing: F063 importance of God, 7-10 (asked in all four waves; belief in God, F050, was not asked in 2006). Missing excluded.
- Belonging: F025 names a denomination, as a share of ALL respondents (don't know / no answer count as not belonging).
- Practice: F028 attends monthly or more often. Missing excluded.
- Cohorts: born <=1945, 1946-60, 1961-75, 1976-90, 1991+. Cells with n<100 are flagged.

## Method
- Forecast: cohort replacement. Each cohort keeps its 2020 level; the population mix is aged to 2036 using assumed
  survival shares and entrant size (see top of script). These are assumptions, not official demography.
- Range: root-mean-square back-cast error, scaled to 16 years assuming error grows with the square root of time.
  It rests on only two back-casts, so it is a rough range, not a confidence interval.
- Self-test: 2011 predicted from 2006, and 2020 from 2011; compared with "no change" and a linear trend.

## Back-cast result
Cohort replacement is not clearly better than "no change". Linear trend is much worse for believing, worse for
belonging in 2020, but closer for practice. The same back-casts set the forecast range, so the range is not
independently tested.

## Cohorts and small samples
- Cohorts use whole birth years, both ends included (1945 is in "<=1945", 1946 in "1946-60"). Birth year is X002; if missing, wave year minus age (may be off by one year).
- In the forecast a cohort with n < 50 in the base wave takes the level of the next older cohort (min_n in the code). So in the 2011-from-2006 back-cast, people born 1991+ (not yet adults in 2006) are assumed to behave like the 1976-90 cohort.
- The oldest cohort has nobody older to borrow from, so it always uses its own value, with a printed warning if n < min_n (in 2020 it has n of about 61-65). The code stops only if it is empty.
- Cohort cells with n < 100 are flagged in results_by_cohort.csv. Sampling error of cohort levels is not included in the forecast range.
- `min_n_sensitivity` in results_forecast.csv shows the 2036 estimate for thresholds 30, 50, 100 and 150.

## Limitations
- Belonging counts missing answers as "not belonging". The 2020 wave has 21% missing, so the 2020 drop and the wide forecast range for belonging are partly an artefact of this choice.
- Believing (importance of God 7-10, missing excluded) is 59.5% in 2020. The [official Ukraine 2020 report](https://www.sapiens.com.ua/publications/socpol-research/140/WVS_UA_2020_report_ENG_WEB.pdf) gives 56.3% for the same scale, probably because it treats "don't know" differently.
- Only two back-casts exist, so the forecast range is rough.
- F025 in 2020 looks inconsistent: very few "no denomination" and many missing answers. If missing answers are excluded
  instead, belonging in 2020 is close to 97%. Check the codebook before relying on this dimension.
- 2020 coverage excludes Crimea and non-government-controlled areas of Donetsk and Luhansk regions.
- No data after the 2022 full-scale invasion.

## Repository contents
- `religion2036.py` (analysis), `make_charts.py` (charts, needs matplotlib)
- `results/` tables, `charts/` figures
- `SCENARIO.md` one-page scenario, `MY_FORECAST.md`, `AI_log.md`

## Charts
![Forecast to 2036](charts/forecast.png)
![Cohorts by wave](charts/cohorts.png)
![Back-cast](charts/backcast.png)

## Data
World Values Survey: Time-Series (1981-2022), v5.0, https://www.worldvaluessurvey.org. Raw data are not included.
Get them from the WVS site and keep only S003 = 804. Columns needed: S020, S017, X002, X003, F025, F028, F063.
