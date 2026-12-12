"""One-day-ahead backtest. Run python insights/report.py from the project."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

OUT = Path(__file__).resolve().parent
df = pd.read_excel(OUT.parent / 'data/laporan_iklim_harian-250124221726.xlsx')
df.index = pd.to_datetime(df.TANGGAL, dayfirst=True)
df = df.sort_index()
assert df.index.is_unique and (df.index.to_series().diff().dropna() == pd.Timedelta(days=1)).all()
weather = df[['TX', 'FF_AVG', 'RR']].apply(pd.to_numeric, errors='coerce').replace([8888, 9999], np.nan)
# Exclude missing targets. Shift before filtering so a lag always means one calendar day.
X = weather[['TX','FF_AVG']].shift(1)
y = weather.RR
valid = y.notna() & X.notna().all(axis=1)
rows = []
for date in df.index[-7:]:
    if not valid.loc[date]:
        continue
    train = valid & (df.index < date)
    assert df.index[train].max() < date
    model = RandomForestRegressor(n_estimators=300, min_samples_leaf=3, random_state=42)
    model.fit(X.loc[train], y.loc[train])
    pred = model.predict(X.loc[[date]])[0]
    rows.append([date.date(), int(train.sum()), y.loc[date], y.loc[train].median(), pred])

res = pd.DataFrame(rows, columns=['date','n_train','observed_mm','median_mm','forest_mm'])
assert len(res) == 7 and y.isna().sum() == 4
for name in ['median','forest']:
    err = abs(res[name+'_mm'] - res.observed_mm)
    res[name+'_absolute_error_mm'] = err
    print(name, 'MAE', err.mean(), 'median AE', err.median(), 'RMSE', np.sqrt((err**2).mean()))
    print('Range of MAE, omitting one test day at a time:', ((err.sum()-err)/(len(err)-1)).agg(['min','max']))
res.round(4).to_csv(OUT/'results.csv', index=False)

