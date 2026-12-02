# AI-use log

Assignment: "Religion in Europe in 2036" (Ukraine, WVS Time Series 1981-2022 v5.0)
Tool: Claude (free tier), model Claude Sonnet 5.5, claude.ai chat
Dates: 2026-12-01 to 2026-12-02
All prompts are copied exactly as typed (original language kept). The AI's own work is summarised under "What came back".

---

## Prompt 1 (2026-12-01)
> I am working on a sociology data analysis assignment: "Religion in Europe in 2036".
> I downloaded dataset file named "WVS_Time_Series_1981_2022_csv_v5_0.csv" and I want to analyze Ukraine. I will pin it into github.

**What came back:** advice not to upload the full WVS file to GitHub (WVS conditions forbid redistributing data files; file size limits) and a Python script to extract Ukraine (S003 = 804).
**What I did:** used the advice and the script. I did not upload the full file.

## Prompt 2 (2026-12-01)
> давай я тобі його кину розпакований і ти мені сам дістанеш конкретно про Україну

**What came back:** the AI said the full file may be too large for the chat and repeated the local extraction option.
**What I did:** ran the extraction script on my own computer instead.

## Prompts 3-4 (2026-12-01)
Two screenshots with no text: a `FileNotFoundError` in PyCharm, then the script running with `Not found: []`.
**What came back:** the AI found that my file name had a hyphen (`1981-2022`) where the code had an underscore, and said the running script should not be stopped.
**What I did:** corrected the file name in line 98 and re-ran.

## Prompt 5 (2026-12-01)
> є 6600

**What came back:** the AI said 6600 equals the sum of the four Ukrainian waves (2811 + 1000 + 1500 + 1289).
**What I did:** accepted it. The extract was then attached.

## Prompt 6 (2026-12-01)
Attached `wvs_ukraine.csv` (6600 rows), no text.
**What came back:** the AI checked variable codes and made an exploratory report in Ukrainian (a Google-Docs-style document).
**What I did:** set this report aside (see prompt 7); it is not part of the project.

## Prompt 7 (2026-12-01)
> ну по перше мій проект має бути на англійській, але поки давай без цього файлу. ось вимоги
> 1. A small system (code or notebook) that calculates believing, belonging and practice by birth cohort and by wave.
> 2. A forecast of each of the three dimensions to 2036, with a range (not a single number).
> 3. A self-test: use your system to "predict" a past wave you already have (a back-cast) and show how close it gets.
> 4. A one-page scenario for a general reader: what religion in your country will look like in 2036, and why.

**What came back:** `religion2036.py` (cohorts, forecast by cohort replacement, back-cast of 2011 and 2020), result tables, `SCENARIO.md`, `README.md`.
**What I did:** used the code and results; the AI chose the variables (F063 for believing, F025 for belonging, F028 for practice), the cohorts and the ageing assumptions. I kept the English files and dropped the Ukrainian report.

## Prompt 8 (2026-12-01)
> мені потрібно це опублікувати все на гітхаб
> 1. Create your OWN GitHub repository (personal, not your group's). Make it public so that I can open it without an invitation.
> 2. Put everything in it: the code/notebook, the results (tables and charts), the one-page scenario, MY_FORECAST.md, and the AI-use log (for example, as AI_log.md).

**What came back:** `make_charts.py`, three charts, a `MY_FORECAST.md` template, a first `AI_log.md`, `.gitignore` and a zip of the repository without the raw data.
**What I did:** used the package. `MY_FORECAST.md` is a template that I fill in myself.

## Prompts 9-10 (2026-12-01 and 2026-12-02)
> а ти впевнений шо ти там все правильно написав? Я зараз скачаю цей файл і будем по порядку опрацьовувати і закидати на гітхаб

(sent twice)

> а ти вписав десь всі ці вийнятки ?

**What came back:** the AI re-ran the code from the zip and recalculated all 66 rows of the wave and cohort tables a second way (pandas): no mismatches. It admitted weak points: belonging in 2020 (21% missing answers counted as "not belonging"), my believing figure (59.5%) vs the official 56.3%, only two back-casts behind the range, and its own ageing assumptions. It then added these limits to `SCENARIO.md`, `README.md` and the log.
**What I did:** asked for the limits to be written into the files, and they were.

## Prompt 11 (2026-12-02)
> гаразд як це все добавляти в гітхаб

**What came back:** step-by-step instructions for creating a public repository and uploading the files in the browser.
**What I did:** followed them.

## Prompts 12-13 (2026-12-02)
> Чи правильно рахуються когорти на межі років (наприклад, хто народжений у 1945, 1960, 1975, 1990) і як поводиться код, якщо в якійсь хвилі/когорті мало спостережень?

> так

**What came back:** an explanation (boundaries are inclusive on both ends; cohorts with n < 50 borrow the value of the next older cohort) and, after "так", code changes: the oldest cohort uses its own value with a warning, a `min_n_sensitivity` column (thresholds 30, 50, 100, 150 all give the same 2036 values) and a new README section.
**What I did:** accepted the changes.

## Prompt 14 (2026-12-02)
> Які роки та хвилі охоплені для України в базі WVS і які території чи події після 2022 року не відображені в цих даних?

**What came back:** waves 1996, 2006, 2011, 2020; 2020 excludes Crimea and the non-government-controlled parts of Donetsk and Luhansk regions (about 6.5 million people, about 14%); no data after the 2022 full-scale invasion.
**What I did:** used it as background; these limits are already in the README.

## Prompt 15 (2026-12-02)
> А ти брав ще десь дані?

**What came back:** all numbers come from `wvs_ukraine.csv`. Other sources were used only for context (the official WVS Ukraine 2020 report, other surveys quoted in the chat). The survival shares and the size of the new cohort in the forecast are the AI's own assumptions.
**What I did:** asked the AI to add the link to the official report to the README, which it did.

---

## Claim checked
**Claim (AI, prompt 1):** the WVS conditions of use forbid redistributing the data files.
**Source:** World Values Survey download licence, https://www.worldvaluessurvey.org/AJDownloadLicense.jsp
**Result:** correct. Condition (c) says "the data files themselves are not redistributed". That is why the raw data are not in the repository (`.gitignore`).

Other checks in the chat: the AI's table values were recalculated independently (66 of 66 rows match); the number of Ukrainian respondents per wave matches the data file (6600 in total).
