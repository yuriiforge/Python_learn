import polars as pl
import pathlib

SALES_FOLDER = pathlib.Path('sales')

tables = []
for path in SALES_FOLDER.glob("*.xlsx"):
    if path.name.startswith('~$'):
        continue
    table = pl.read_excel(path)
    tables.append(table)

print(tables)
all_tables = pl.concat(tables)
print(all_tables)