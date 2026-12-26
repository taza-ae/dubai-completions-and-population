# How many project units did Dubai finish per 1,000 residents added?

Add declared units and villas in DLD projects marked finished in the calendar year. Divide by the change between consecutive year-end resident estimates and multiply by 1,000. Pool both counts before computing longer-period ratios.

### Main table · 7 rows

Field | Type | Definition
---|---|---
| `year` | integer | Full calendar year of completion |
| `population_start` | integer | Resident estimate at end of previous year |
| `population_end` | integer | Resident estimate at end of this year |
| `net_change` | integer | Difference between year-end resident estimates |
| `growth_pct` | number | Net change as % of starting population |
| `finished_projects` | integer | DLD projects marked finished and completed in the year |
| `project_units` | integer | Declared units plus villas in those projects, including some non-residential units |
| `units_per_project` | number | Mean declared units plus villas per finished project |
| `units_per_1000_added` | number | Declared project units per 1,000 net residents added |
| `units_per_1000_start` | number | Declared project units per 1,000 starting residents |

A blank CSV field or JSON null denotes missing or inapplicable data. [All tables and columns](tables.json) · [Method and definitions](METHOD.md)
