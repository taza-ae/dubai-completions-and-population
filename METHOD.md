# Comparing project completions with population change

## Source definitions

1. [Dubai Land Department open data](https://dubailand.gov.ae/en/open-data/real-estate-data/), Projects table on [Dubai Data](https://data.dubai/), as loaded 1 December 2026. [Taza’s annual aggregates](https://github.com/taza-ae/dubai-homes-pipeline/blob/73bcf48f99eb05d108c9ba8d250c1558f6381dbf/data/finished_by_year.csv) supply project counts and declared units plus villas for projects marked FINISHED, grouped by completion date. The upstream column is called `homes_finished`. We call it `project_units` because the unit field can include hotel rooms, shops and offices. [Selection and limitations](https://github.com/taza-ae/dubai-homes-pipeline/blob/73bcf48f99eb05d108c9ba8d250c1558f6381dbf/METHOD.md). We exclude 2026, a partial year. Announced end dates, expected deliveries, occupancy dates and construction permits have no role here.
2. Dubai Statistics Center, now Dubai Data and Statistics Establishment (DDSE), *Estimated Population by Community*, dataset 2123655 on [Dubai Data](https://data.dubai/). [Taza’s totals](https://github.com/taza-ae/dubai-growth/blob/a787a7577190d5992d23c6c0da9fa388665e13a1/data/population_totals.csv) give year-end estimated residents in 2018–2025. We use the revised series throughout. Estimated residents differ from the daytime population, household counts and registered moves. Taza’s [source notes](https://github.com/taza-ae/dubai-growth/blob/a787a7577190d5992d23c6c0da9fa388665e13a1/METHOD.md) explain the change in community codes. The series crosses a revision in population estimation, so growth need not be measured on an identical footing in all years.
3. DDSE, Statistical Yearbook 2024, [table 01-06](https://www.dsc.gov.ae/Report/DSC_SYB_2024_01_06.pdf) and [table 01-03](https://www.dsc.gov.ae/Report/DSC_SYB_2024_01_03.pdf). For the separate household check, the script records the published 2024 and 2022 individual counts in households (3,329,400 and 2,887,000) and residential combines (918,800 and 831,000). Their differences sum to the total population change over those endpoints. The category counts for 2023 sum to 300 fewer residents than the total. No adjustment is made and no annual category ratio is reported. These observations are embedded as numbers in the script for the two-year calculation. The original publications are not bundled.

## Calculations and files

Each row of [data.csv](data.csv) is a full calendar year Y. Let P be the resident estimate at end-Y, B the resident estimate at end-(Y − 1), U the units and villas declared in projects finished during Y and F the count of those projects.

| Field | Definition |
|---|---|
| `year` | Y from 2019 through 2025 |
| `population_start`, `population_end` | B and P, estimated residents |
| `net_change`, `growth_pct` | P − B and 100 × (P − B) ÷ B |
| `finished_projects`, `project_units` | F and U |
| `units_per_project` | U ÷ F |
| `units_per_1000_added` | 1,000 × U ÷ (P − B) |
| `units_per_1000_start` | 1,000 × U ÷ B |

[windows.csv](windows.csv) includes all 28 contiguous intervals from one to seven years. First and last years are inclusive. We sum U and divide by the sum of the annual net changes, checking that the latter equals the difference between endpoint populations. The second ratio, `units_per_1000_start_years`, divides 1,000 times pooled U by the sum of annual starting populations. The denominator counts a resident present across multiple years multiple times. This is an annual rate relative to starting population. `mean_annual_ratio` is the arithmetic mean of annual units per 1,000 added. Only the pooled ratio weights each annual value by the corresponding population increase.

[omissions.csv](omissions.csv) repeats the pooled calculations while excluding both counts in the named year or years. [residents.csv](residents.csv) holds U fixed over 2023–2024 and varies the measured population between all residents and those living in households. All denominators here are positive. A period with zero or negative net growth would require a different interpretation and the script stops for such annual inputs. Ratios are calculated before rounding to five decimals.

The numerator records gross project completions as classified in this edition, without adjustments for demolitions, conversions or whether properties are occupied. The denominator is a net change in residents and includes revisions. Neither source identifies how many people occupy a completed unit. No assumptions are made about household size or future demand.

## Rebuild

Run `python3 build.py --check` in the repository root with Python 3.9 or later and no additional packages. The script checks SHA-256 for each bundled CSV against [sources.json](sources.json), rebuilds the tables and SVGs in memory and compares the bytes. Drop `--check` to write them. Run `python3 notebook.py` for a separate calculation from the release files. [records.json](records.json) preserves the order and values of [data.csv](data.csv), with numbers stored as numbers. Missing values in CSV are empty cells. The source manifest pins the public CSVs by revision and digest. The offline build cannot check subsequent changes to publications or service terms.

## Attribution and terms

Adapted data retain the [Dubai Open Data Licence](https://data.dubai/), available from the original dataset pages. Credit Dubai Land Department and Dubai Statistics Center, now DDSE, and link to the sources where practicable. Taza compiled the project and population tables and calculated these comparisons. The original statistical yearbook remains with its publisher. This analysis carries no government endorsement.
