# quant-prep

2027 yazı finans / quant stajı için hazırlık çalışmalarım (olasılık, istatistik, SQL, Python).

## Kurulum

```bash
uv sync
```

Notebook'lar için: `uv run jupyter lab`

## Klasörler

| Klasör | İçerik |
|---|---|
| `src/quant_prep/` | Ortak kod: `sim.py` (RNG, Monte Carlo), `data.py` (yfinance + Parquet cache), `stats.py` |
| `faz1/` | Faz 1 haftalık notebook'ları (olasılık, istatistik) |
| `faz2/` | Faz 2 çalışmaları |
| `sql/` | SQL çözümleri (`lc<numara>_<kisa_ad>.sql`) |
| `data/` | İndirilen veri cache'i (git'e girmez) |
| `notlar/` | Hata defteri ve notlar |

## İlerleme

| Faz | Hafta | Konu | Bulmaca | SQL | Durum |
|---|---|---|---|---|---|
| 1 | 1 | Olasılık temelleri | 0/15 | 0/10 | devam ediyor |
| 1 | 2 | Dağılımlar | 0/20 | 0/20 | başlamadı |
| 1 | 3 | Hipotez testleri ve bootstrap | 0/25 | 0/32 | başlamadı |
| 1 | 4 | Regresyon | 0/30 | 0/40 | başlamadı |

Hedefler kümülatiftir.
