"""Rebuild all published research tables and charts offline. Python 3.9+."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET


HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true", help="Compare all outputs without writing")
args = parser.parse_args()
inputs = {}
for entry in json.loads((HERE / "sources.json").read_text(encoding="utf-8")):
    raw = (HERE / entry["file"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != entry["sha256"]:
        raise ValueError("Source checksum mismatch for " + entry["file"])
    inputs[Path(entry["file"]).stem] = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))


def jsonfile(name, value):
    save(name + ".json", json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))


def save(name, text):
    data = (text.rstrip() + "\n").encode("utf-8")
    if args.check:
        if (HERE / name).read_bytes() != data:
            raise ValueError(f"Difference in {name}")
        print("Verified", name)
    else:
        (HERE / name).write_bytes(data)


def table(name, rows):
    text = io.StringIO()
    writer = csv.DictWriter(text, list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    save(name + ".csv", text.getvalue())


INK, MUTED, TEAL, ORANGE, RULE = "#10284c", "#49616c", "#077568", "#b64216", "#d5dfdf"
svg = []


def label(x, y, text, size=21, color=INK, weight=400, anchor="start"):
    svg.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" '
               f'font-weight="{weight}" fill="{color}">{escape(str(text))}</text>')


def line(x1, y1, x2, y2, color=RULE, width=1):
    svg.append(f'<path d="M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}" '
               f'stroke="{color}" stroke-width="{width}" fill="none"/>')


def dot(x, y, color=TEAL, radius=7):
    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}"/>')


def begin(height, section, title, subtitle):
    svg.clear()
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 {height}" '
                f'width="1060" height="{height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle)}</desc>',
                '<rect width="100%" height="100%" fill="#ffffff"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    label(38, 45, "TAZA     /     DUBAI     +     " + section.upper(), 18, TEAL, 700)
    label(38, 98, title, 37, INK, 700)
    label(38, 138, subtitle, 21, MUTED)


def finish(name, height, credit):
    line(38, height - 66, 1022, height - 66)
    label(38, height - 26, "Taza  ·  taza.ae      /      " + credit, 17, MUTED)
    svg.append("</g></svg>")
    text = "\n".join(svg)
    ET.fromstring(text)
    save(name + ".svg", text)


def primary(rows):
    table("data", rows)
    jsonfile("records", rows)


def bar(y, value, maximum, text, start=295, length=563, color=TEAL, h=24):
    assert 0 <= value <= maximum
    line(start, y, start+length, y, "#e6eff1", h)
    line(start, y, start+length*value/maximum, y, color, h)
    label(1018, y+7, text, 21, INK, 700, "end")


population = {int(r["year"]): int(r["population"]) for r in inputs["population_totals"]}
projects = {int(r["completion_year"]): r for r in inputs["finished_by_year"]}
years = list(range(2019, 2026))
assert sorted(population) == [2018] + years
rows = []
for y in years:
    p = projects[y]
    assert p["counted_to"] == str(y)+"-12-31"
    n = int(p["homes_finished"])
    assert n == int(p["of_which_dated_same_year"])+int(p["of_which_dated_other_year_or_undated"])
    count = int(p["projects"])
    change = population[y]-population[y-1]
    assert change > 0 and n > 0
    rows.append(dict(year=y, population_start=population[y-1], population_end=population[y],
                     net_change=change, growth_pct=round(100*change/population[y-1],5),
                     finished_projects=count, project_units=n, units_per_project=round(n/count,5),
                     units_per_1000_added=round(1000*n/change,5),
                     units_per_1000_start=round(1000*n/population[y-1],5)))
assert sum(r["net_change"] for r in rows) == 1388025
assert [r["year"] for r in sorted(rows,key=lambda r: r["units_per_1000_added"])[:2]] == [2024,2025]
primary(rows)


def aggregate(group):
    units = sum(r["project_units"] for r in group)
    added = sum(r["net_change"] for r in group)
    return dict(project_units=units, net_change=added,
                units_per_1000_added=round(1000*units/added, 5),
                units_per_1000_start_years=round(1000*units/sum(r["population_start"] for r in group), 5),
                mean_annual_ratio=round(sum(1000*r["project_units"]/r["net_change"]
                                           for r in group)/len(group), 5))


spans = []
for i, start in enumerate(years):
    for j, end in enumerate(years[i:], i):
        result = aggregate(rows[i:j+1])
        assert result["net_change"] == population[end]-population[start-1]
        spans.append(dict(first_year=start, last_year=end, length=end-start+1, **result))
assert len(spans) == 28
table("windows", spans)
omissions = []
for y in years:
    omissions.append(dict(omitted_years=str(y), **aggregate([r for r in rows if r["year"] != y])))
omissions.append(dict(omitted_years="2020 and 2021", **aggregate([r for r in rows if r["year"] not in (2020,2021)])))
table("omissions", omissions)

# Endpoint differences transcribed from DDSE Statistical Yearbook 2024, table 01-06.
# The household and residential combine categories reconcile at these two dates.
household_gain = 3329400 - 2887000
other_gain = 918800 - 831000
assert household_gain + other_gain == population[2024]-population[2022]
units = sum(r["project_units"] for r in rows if r["year"] in (2023,2024))
contrast = [dict(first_year=2023, last_year=2024, population_scope=scope, net_change=change,
                 project_units=units, units_per_1000_added=round(1000*units/change, 5))
            for scope, change in (("all_residents", household_gain+other_gain), ("household_residents", household_gain))]
table("residents", contrast)

height = 690
begin(height, "Project completions", "More units in 2025, still below 100 per 1,000",
      "Units and villas in finished DLD projects per 1,000 residents added to Dubai’s year-end estimate")
for i, r in enumerate(rows):
    value = r["units_per_1000_added"]
    y = 223+i*55
    label(38, y+7, r["year"], 22, INK, 700)
    bar(y, value, 500, f"{value:.1f}", 154, 725, ORANGE if value<100 else TEAL, 27)
for x in range(0, 501, 100):
    label(154+725*x/500, 184, x, 18, MUTED, anchor="middle")
line(299, 195, 299, 582, INK, 2)
finish("chart", height, "DLD and DDSE   •   2019–25   •   Declared project counts include some non-residential units.")

height = 670
begin(height, "Two annual counts", "A small population gain can lift the ratio",
      "Finished project units and net population change  /  Separate scales for the two series")
for x, name, color in ((154, "Project units", TEAL), (600, "Residents added", ORANGE)):
    label(x, 200, name, 21, color, 700)
for i, r in enumerate(rows):
    y = 246+i*52
    label(38, y+7, r["year"], 21, INK, 700)
    for x, key, maximum, color in ((154, "project_units", 40000, TEAL), (600, "net_change", 350000, ORANGE)):
        value = r[key]
        line(x, y, x+285, y, "#e6eff1", 22)
        line(x, y, x+285*value/maximum, y, color, 22)
        label(x+396, y+7, f"{value:,}", 21, INK, 700, "end")
finish("counts", height, "DLD and DDSE   •   2019–25   •   Each bar begins at zero. Read magnitudes within each column.")

height = 629
begin(height, "Three years at a time", "A longer window smooths the swings",
      "Project units per 1,000 residents added  /  Three-year totals for both counts")
three = [s for s in spans if s["length"] == 3]
for i, r in enumerate(three):
    y = 220+i*61
    value = r["units_per_1000_added"]
    label(38, y+7, f'{r["first_year"]}–{r["last_year"]}', 22, INK, 700)
    bar(y, value, 300, f"{value:.1f}", 226, 645, TEAL if i<4 else ORANGE, 29)
label(38, 521, "Each window shares two years with the one before it.", 20, MUTED)
finish("windows", height, "DLD and DDSE   •   Declared units and villas in finished projects   •   Population measured at year-end")

height = 476
begin(height, "Population definitions", "The result changes with whom we count",
      "59,112 units in finished projects during 2023 and 2024  /  Per 1,000 additional residents")
assert units == 59112
for i, r in enumerate(contrast):
    y = 214+i*76
    label(38, y+7, ("All residents", "Household residents")[i], 21, INK, 700)
    v = r["units_per_1000_added"]
    bar(y, v, 150, f"{v:.1f}", 310, 564, TEAL if i==0 else ORANGE, 30)
label(38, 368, "The second row excludes changes in the population of residential combines.", 20, MUTED)
finish("residents", height, "DLD and DDSE   •   Yearbook 2024, table 01-06   •   Population change from end-2022 to end-2024")
