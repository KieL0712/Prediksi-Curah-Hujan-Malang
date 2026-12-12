from pathlib import Path
import csv

folder = Path(__file__).resolve().parent
with (folder / 'results.csv').open(encoding='utf-8-sig') as f:
    data = list(csv.DictReader(f))

rows = []
# Remove one date from scoring only. This is not a model refit.
from statistics import mean
columns = ['excluded_day','days_scored','median_mae_mm','forest_mae_mm','forest_minus_median_mm']
assert len(data)==7
for omit in ['none']+[r['date'] for r in data]:
    subset = [r for r in data if r['date']!=omit]
    m,f = [mean(float(r[model+'_absolute_error_mm']) for r in subset) for model in ['median','forest']]
    rows.append([omit,len(subset),round(m,3),round(f,3),round(f-m,3)])
assert all(r[1]==6 for r in rows[1:])

assert rows and all(len(r) == len(columns) for r in rows)
with (folder / 'detail.csv').open('w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(columns)
    writer.writerows(rows)
