"""Simülasyon yardımcıları."""

from collections.abc import Callable

import numpy as np


def rng(seed: int = 42) -> np.random.Generator:
    """Tekrarlanabilir bir NumPy rastgele sayı üreteci döndürür."""
    return np.random.default_rng(seed)


def mc_estimate(
    fn: Callable[[np.random.Generator, int], np.ndarray],
    n: int,
    seed: int = 42,
) -> tuple[float, float]:
    """Monte Carlo tahmini: (ortalama, standart hata).

    `fn(gen, n)` n adet örnek (ör. 0/1 olay göstergeleri) içeren bir dizi döndürmeli.
    """
    samples = np.asarray(fn(rng(seed), n), dtype=float)
    mean = float(samples.mean())
    stderr = float(samples.std(ddof=1) / np.sqrt(samples.size))
    return mean, stderr
