"""Fiyat verisi indirme ve cache."""

from pathlib import Path

import polars as pl

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def get_prices(ticker: str, start: str, end: str) -> pl.DataFrame:
    """`ticker` için günlük fiyatları döndürür; data/<ticker>.parquet olarak cache'ler.

    Not: cache dosyası tarih aralığından bağımsızdır; farklı aralık için dosyayı silin.
    """
    path = DATA_DIR / f"{ticker}.parquet"
    if path.exists():
        return pl.read_parquet(path)

    import yfinance as yf

    raw = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)
    if raw is None or raw.empty:
        raise ValueError(f"{ticker} için veri bulunamadı ({start} – {end})")
    if raw.columns.nlevels > 1:  # yfinance tek ticker için de MultiIndex döndürebilir
        raw.columns = raw.columns.get_level_values(0)
    df = pl.from_pandas(raw.reset_index()).rename(str.lower)

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df.write_parquet(path)
    return df
