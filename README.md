<p align="center"><a href="https://taza.ae/research/studies/dubai-completions-and-population/?utm_source=github&utm_medium=referral&utm_campaign=dubai-completions-and-population&utm_content=cover"><img src="cover.jpg" alt="Dubai’s 2025 total of 31,911 units and villas in projects marked finished was 33% above 2024. Relative to the net population increase, that was 96 units per 1,000 added residents, the second-lowest ratio in 2019–2025." width="100%"></a></p>

# How many project units did Dubai finish per 1,000 residents added?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669643.svg)](https://doi.org/10.5281/zenodo.25669643) &nbsp; **2019–2025 · DLD register as of 1 December 2026** · [Read the study on Taza](https://taza.ae/research/studies/dubai-completions-and-population/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-completions-and-population/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-completions-and-population) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

**Dubai recorded a third more units in finished projects in 2025 than in 2024. Yet the 2025 total still amounted to just 96 units for every 1,000 people added to the emirate’s resident estimate. Only 2024 had a lower ratio in the seven years we could compare.**

The two counts behind that result both grew. Projects marked finished in 2025 carried 31,911 declared units and villas in the Dubai Land Department register, up from 23,984. Over the same year Dubai’s estimated population rose by 332,100, the largest annual increase in this series.

A longer comparison helps explain how the two numbers can move so differently. In 2023–2025, the project register recorded 19.5% more units reaching completion than in 2019–2021. **The net population increase was three times as large.** Change the question to how much was completed relative to the population already living in Dubai, though, and the two periods look almost identical.

[Annual figures](data.csv) · [All 28 time windows](windows.csv) · [Leave out a year](omissions.csv) · [Population definitions](residents.csv) · [Method and sources](METHOD.md)

![In 2025 Dubai had 96.1 project units per 1,000 residents added, up from 87.6 in 2024. The ratio reached 475.3 in 2020 when population growth was slower.](chart.svg)

**A note on what the register counts.** The figures add the units and villas declared in projects that DLD marks as finished. Some units are hotel accommodation, shops or offices. A project completion date also tells us little about when people move in. The comparison below puts two official series on a common timeline. It cannot establish how many homes Dubai needs or whether there is a shortage.

## Why 2025 looks different depending on the measure

Dubai finished more projects in 2025 and the average completed project was larger. The register shows 138 finished projects against 121 in 2024, a rise of 14.0%. Units per project rose from 198 to 231, up 16.7%. Together those changes raised the unit count by 33.1%.

The net population increase grew by 21.2% between the same two years. Put the 33.1% gain in units over the 21.2% gain in additional residents, and the units-per-1,000 ratio rose by 9.7%. It recovered some of the ground lost in 2024, when both the average project size and the number of finished projects had fallen.

| Year | Finished projects | Units and villas | Net residents added | Units per 1,000 added | Units per 1,000 at start of year |
|---|---:|---:|---:|---:|---:|
| 2019 | 90 | 25,214 | 163,625 | 154.1 | 7.90 |
| 2020 | 90 | 26,282 | 55,300 | 475.3 | 7.83 |
| 2021 | 84 | 24,652 | 67,100 | 367.4 | 7.23 |
| 2022 | 137 | 38,804 | 239,700 | 161.9 | 11.16 |
| 2023 | 131 | 35,128 | 256,300 | 137.1 | 9.45 |
| 2024 | 121 | 23,984 | 273,900 | 87.6 | 6.03 |
| 2025 | 138 | 31,911 | 332,100 | 96.1 | 7.51 |

The last two columns ask different questions. The first sets one year’s completions against one year’s change in the population estimate. The second sets the same completions against the population at the previous year-end. In 2025 those two denominators were 332,100 and 4,248,200. Each is useful, as long as the reader knows which one is in the headline.

## What made 2020 look so large?

The most striking year on the first chart had the same count of finished projects as 2019. Those 90 projects carried 1,068 more units than the previous year’s 90. The population gain, meanwhile, fell from 163,625 to 55,300. That is how the ratio more than tripled with just a modest rise in completions.

![Separate yearly counts of units and net additional residents. The two lowest population increases occurred in 2020 and 2021.](counts.svg)

The contrast with 2022 is instructive. That year had the highest unit count in the series, 38,804, as well as the most completions relative to its starting population. Yet its 162 units per 1,000 additional residents were barely a third of the 2020 figure. Ranking the years by completions and ranking them by completions relative to net population growth put different years at the top.

Population growth here means the change in estimated residents between two year-ends. It includes the balance of people moving in and out, births and deaths, and can reflect revisions. Calling the increase a count of newcomers would misstate the evidence.

## Three years at a time

Completions can arrive in batches. One large project finishing in January instead of December can affect two annual rates. To reduce the influence of a single completion date, we pooled three years of declared units and three years of net population change. Each of the five resulting windows had a lower rate than the previous one.

![Project units per 1,000 residents added fell from 266 in 2019–2021 to 106 in 2023–2025 across five overlapping three-year windows.](windows.svg)

| Three-year window | Project units | Net population gain | Units per 1,000 added | Annual units per 1,000 starting residents |
|---|---:|---:|---:|---:|
| 2019–2021 | 76,148 | 286,025 | 266.2 | 7.65 |
| 2020–2022 | 89,738 | 362,100 | 247.8 | 8.76 |
| 2021–2023 | 98,584 | 563,100 | 175.1 | 9.29 |
| 2022–2024 | 97,916 | 769,900 | 127.2 | 8.77 |
| 2023–2025 | 91,023 | 862,300 | 105.6 | 7.62 |

For the final column we divide the three-year unit count by the sum of the three annual starting populations and multiply by 1,000. On that measure the first and last windows differ by less than half a percent. Measured against the population increase, the later figure is about 60% lower.

Each neighbouring pair of windows shares two years of observations. This is a way of checking the sensitivity to dates, and the five windows should not be treated as independent evidence. The first and last windows do have entirely separate calendar years.

## The difference between 148 and 211

From the end of 2018 to the end of 2025, Dubai’s resident estimate went from 3,192,275 to 4,580,300. The difference is 1,388,025 people. The seven calendar years in between accounted for 205,975 units in finished projects. Dividing those totals gives **148.4 units for every 1,000 residents added**.

A spreadsheet averaging the seven annual ratios gives 211.3 instead. It gives 2020 the same weight as 2025 even though the net increase in residents was about six times as large in 2025. For a question about all the residents added over the full period, the pooled figure is the appropriate one.

We also ran the comparison seven times with one year omitted. The resulting rates range from 134.8 without 2020 to 164.8 without 2025. Removing both years with the smallest population increases, 2020 and 2021, gives 122.5. The [omission checks](omissions.csv) remove each year’s unit and population changes together, so no year contributes to only one side of the comparison.

## How much does the definition of a resident matter?

Dubai’s statistics agency separates people living in households from people in a category it calls *residential combines*. The two categories are shown separately in [Dubai’s 2024 statistical yearbook, table 01-06](https://www.dsc.gov.ae/Report/DSC_SYB_2024_01_06.pdf). The distinction matters when a population total is used to discuss a market for individual flats.

Between the end of 2022 and the end of 2024 the estimated population in households grew by 442,400. The residential combines category grew by 87,800. Together they account for the 530,200 increase in the emirate’s resident estimate. Over the same two years finished projects carried 59,112 units and villas.

![For completions during 2023 and 2024, using only the increase in household residents raises the ratio from 111.5 to 133.6 units per 1,000.](residents.svg)

Keeping the project count fixed and using just the increase in household residents raises the ratio by about one fifth. The exercise changes only the denominator. People in households may share accommodation, and some units in the register have other uses. The household measure still cannot turn this comparison into a measure of unmet demand.

We chose these endpoints because both reconcile with the [yearbook’s population totals](https://www.dsc.gov.ae/Report/DSC_SYB_2024_01_03.pdf). The two category estimates for 2023 sum to 3,974,000, while the total is 3,974,300. We retain the published total in the annual calculations and make no allocation of the 300-person difference.

## Questions about timing and coverage

**Why stop in 2025 when the register includes 2026?** The [project file](https://github.com/taza-ae/dubai-homes-pipeline/blob/73bcf48f99eb05d108c9ba8d250c1558f6381dbf/METHOD.md) reflects 1 December 2026. Its latest year was still incomplete and the [population series](https://github.com/taza-ae/dubai-growth/blob/a787a7577190d5992d23c6c0da9fa388665e13a1/METHOD.md) ends in 2025. We use only complete calendar years with a resident estimate at each end. The 2018 estimate supplies the starting population for 2019.

**Do these numbers use delivery dates promised by developers?** We group projects by the recorded completion date and require a finished status. Registered end dates can change. Using them would answer a question about schedules and could put units in another year.

**Can this tell us whether rents will rise?** The register alone leaves out occupancy, existing vacant stock, removals, household formation and the mix of homes people can afford. A citywide count also obscures differences between locations. Changes in statistical methods matter as well. The statistics agency revised its 2022–2024 estimates using a register-based approach. Taza uses the revised series throughout.

The [full method](METHOD.md) identifies the original publishers, defines the denominators and includes a reproducible calculation for every contiguous window from one to seven years.

## بالعربية

<p dir="rtl" lang="ar">بلغ عدد الوحدات والفلل المسجّلة في المشاريع المكتملة في دبي عام ٢٠٢٥ نحو ٣١٬٩١١ وحدة، بزيادة ٣٣٪ عن عام ٢٠٢٤. وبلغ صافي الزيادة في عدد السكان ٣٣٢٬١٠٠ نسمة. وبذلك سجّل عام ٢٠٢٥ نحو ٩٦ وحدة لكل ألف نسمة من الزيادة السكانية، وهي ثاني أدنى نسبة بين عامي ٢٠١٩ و٢٠٢٥.</p>

<p dir="rtl" lang="ar">بلغ المعدّل في الفترة من ٢٠٢٣ إلى ٢٠٢٥ نحو ١٠٦ وحدات لكل ألف نسمة من الزيادة، مقابل ٢٦٦ وحدة في الفترة من ٢٠١٩ إلى ٢٠٢١. وعند المقارنة بعدد السكان في بداية كل سنة، تقاربت النتيجتان. وتشمل بيانات المشاريع بعض الوحدات غير السكنية، كما تشمل تقديرات السكان المقيمين في التجمعات السكنية، لذلك لا تحدد هذه الأرقام حجم النقص أو الفائض في المساكن.</p>

## What is in this release

Compare any two years or pool a run of years. How much does the denominator change the picture? [Open the tool](https://taza-ae-dubai-data-desk.static.hf.space/dubai-completions-and-population/explore.html) to change the inputs, download the selected rows or share the comparison. The [complete kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-completions-and-population/dubai-completions-and-population.zip) includes an offline copy in `explore.html`.

**Main table · 7 rows** · [CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field definitions](DATA-DICTIONARY.md) · [Schema](datapackage.json)

- [omissions.csv](omissions.csv) · 8 rows
- [residents.csv](residents.csv) · 2 rows
- [windows.csv](windows.csv) · 28 rows

### Reproduce the analysis

Run `python3 build.py --check` from the extracted folder. [METHOD.md](METHOD.md) describes the inputs, requirements and checks. The [notebook](study.ipynb) works with the local tables. Run `python3 notebook.py` for the same calculation in a terminal.

### Charts and syndication

[High-resolution PNG](chart.png) · Editable SVGs · [Chart](chart.svg) · [Counts](counts.svg) · [Residents](residents.svg) · [Windows](windows.svg)

[Download the story metadata](story.json) for the key result, scope, limitations and attribution. Use the following HTML to publish a chart with a credit and a link to the interactive version.

```html
<iframe title="How many project units did Dubai finish per 1,000 residents added?" src="https://taza.ae/research/desk/dubai-completions-and-population/embed.html" width="100%" height="720" loading="lazy" referrerpolicy="no-referrer" style="border:0"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-completions-and-population/">Taza Research (taza.ae)</a> · How many project units did Dubai finish per 1,000 residents added?<br>Data from Dubai Land Department · Dubai Statistics Center and Dubai Data and Statistics Establishment.</p>
```

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-completions-and-population/), “How many project units did Dubai finish per 1,000 residents added?” v1.0.0. Data from Dubai Land Department · Dubai Statistics Center and Dubai Data and Statistics Establishment. https://doi.org/10.5281/zenodo.25669643

[Data and artwork terms](NOTICE.md) · [Software licence](LICENSE) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

### Related Taza studies

- [When does Dubai rent stop covering the mortgage?](https://github.com/taza-ae/dubai-rent-vs-mortgage)
- [Dubai home prices in 19 currencies](https://github.com/taza-ae/dubai-home-prices-in-foreign-currencies)
- [Taza Data Desk · all studies and downloads](https://taza-ae-dubai-data-desk.static.hf.space/)
