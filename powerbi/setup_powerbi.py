"""Configure the PBIP model to your local Gold folder (run while Power BI is closed)."""
from pathlib import Path
import argparse
import json

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--gold-data", type=Path, default=here.parent / "gold" / "data")
parser.add_argument("--reset", action="store_true", help="Restore portable placeholder paths before committing to Git.")
args = parser.parse_args()
model_path = here / "UA.SemanticModel" / "model.bim"
model = json.loads(model_path.read_text(encoding="utf-8"))

files = {}
for table in model["model"]["tables"]:
    name = table["name"]
    folder = "facts" if name.startswith("fact_") else "dimensions"
    files[name] = args.gold_data.resolve() / folder / (name + ".parquet")

if not args.reset:
    missing = [str(p) for p in files.values() if not p.is_file()]
    if missing:
        raise FileNotFoundError("Missing Gold file(s):\n" + "\n".join(missing))
    # Use an equivalent DATE-only copy for Power Query compatibility with Arrow nanoseconds.
    # Gold remains untouched. The date dimension has no time-of-day.
    import pyarrow as pa
    import pyarrow.parquet as pq
    import pyarrow.compute as pc
    date_table = pq.read_table(files["dim_date"])
    for col in ("date", "week_start"):
        idx = date_table.schema.get_field_index(col)
        values = date_table[col]
        as_date = pc.cast(values, pa.date32())
        as_original = pc.cast(as_date, values.type)
        if not pc.all(pc.equal(values, as_original)).as_py():
            raise ValueError(f"{col} has non-midnight times; refusing to truncate.")
        date_table = date_table.set_column(idx, col, as_date)
    local = here / "_local"
    local.mkdir(exist_ok=True)
    files["dim_date"] = local / "dim_date.parquet"
    pq.write_table(date_table, files["dim_date"])

for table in model["model"]["tables"]:
    name = table["name"]
    partition = table["partitions"][0]["source"]
    folder = "facts" if name.startswith("fact_") else "dimensions"
    path = (r"C:\REPLACE_WITH_PROJECT\gold\data" + "\\" + folder + "\\" + name + ".parquet"
            if args.reset else str(files[name]))
    source_line = '    Source = Parquet.Document(File.Contents("' + path.replace('"', '""') + '")),'
    expr = partition["expression"]
    assert isinstance(expr, list) and expr[1].lstrip().startswith("Source = Parquet.Document(")
    expr[1] = source_line

model_path.write_text(json.dumps(model, ensure_ascii=False, indent=2), encoding="utf-8")
print("Portable placeholders restored." if args.reset else "Configured. Open ua_analytics.pbip and refresh the data.")
