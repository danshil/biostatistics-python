"""Helpers for the OpenIntro Biostatistics labs in Python.

load_data(name)   download one of the labs' datasets (cached in ./data) as a DataFrame
book_rng(seed)    a random generator that reproduces the numbers printed in the book's answers
plot_style()      set sensible defaults for the plots
prop_test(...)    test and confidence interval for one or two proportions
"""
from __future__ import annotations

import math
import sys
import urllib.request
import warnings
from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import rdata
from scipy import stats
from scipy.special import ndtri

DATA_DIR = Path(__file__).resolve().parent / "data"
_BOOK = "https://raw.githubusercontent.com/OI-Biostat/oi_biostat_data/master/data"
_SOURCES = {
    "NHANES": "https://raw.githubusercontent.com/cran/NHANES/master/data/NHANES.rda",
    "cdc": "https://raw.githubusercontent.com/OpenIntroStat/openintro/main/data/cdc.rda",
    "icu": "https://raw.githubusercontent.com/cran/aplore3/master/data/icu.rda",
    "chickwts": "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/datasets/chickwts.csv",
}


def load_data(name: str) -> pd.DataFrame:
    """Return a dataset by its original name, for example load_data("prevend.samp")."""
    url = _SOURCES.get(name, f"{_BOOK}/{name}.rda")
    path = DATA_DIR / Path(url).name
    if not path.exists():
        DATA_DIR.mkdir(exist_ok=True)
        path.write_bytes(_download(url))
    if path.suffix == ".csv":
        data = pd.read_csv(path).drop(columns="rownames", errors="ignore")
    else:
        data = _read_rda(path)
    # R names such as body.temp become body_temp, which is easier to use in Python
    data.columns = [str(c).replace(".", "_") for c in data.columns]
    return data


def _download(url: str) -> bytes:
    if sys.platform == "emscripten":  # running inside a web browser
        from js import XMLHttpRequest

        request = XMLHttpRequest.new()
        request.open("GET", url, False)
        request.responseType = "arraybuffer"
        request.send()
        if request.status != 200:
            raise OSError(f"could not download {url} (status {request.status})")
        return request.response.to_py().tobytes()
    with urllib.request.urlopen(url) as response:
        return response.read()


def _read_rda(path: Path) -> pd.DataFrame:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")  # rdata mentions R classes that it does not need
        name, data = next(iter(rdata.read_rda(path).items()))
    if not isinstance(data, pd.DataFrame):
        data = pd.DataFrame({name: np.asarray(data)})
    if pd.api.types.is_numeric_dtype(data.index):
        data = data.reset_index(drop=True)
    for column in data.columns:
        values = data[column]
        if isinstance(values.dtype, pd.Int32Dtype):
            data[column] = values.astype(object).where(values.notna(), np.nan) if values.hasnans else values.astype("int32")
        elif isinstance(values.dtype, pd.StringDtype):
            data[column] = values.astype("str")
    return data


def plot_style() -> None:
    """Set the default figure size and draw a white line between histogram bars."""
    plt.rcParams.update({"figure.figsize": (6, 3.6), "patch.force_edgecolor": True,
                         "patch.edgecolor": "white"})
    pd.set_option("display.max_columns", 20, "display.width", 110)


class BookRNG:
    """Random numbers matching R's set.seed(), with the method names NumPy uses.

    The book's written answers quote simulated results. This class draws the same
    numbers, so your output matches them. In your own work, use
    np.random.default_rng(seed) instead: the calls below work the same way there.
    """

    def __init__(self, seed: int):
        s = seed & 0xFFFFFFFF
        for _ in range(50):
            s = (69069 * s + 1) & 0xFFFFFFFF
        key = np.empty(625, dtype=np.uint32)
        for i in range(625):
            s = (69069 * s + 1) & 0xFFFFFFFF
            key[i] = s
        self._bits = np.random.MT19937()
        self._bits.state = {"bit_generator": "MT19937", "state": {"key": key[1:], "pos": 624}}

    def _uniform(self, n: int) -> np.ndarray:
        return self._bits.random_raw(n) * 2.3283064365386963e-10

    def random(self, size: int | None = None):
        """Uniform numbers between 0 and 1."""
        u = self._uniform(1 if size is None else size)
        return float(u[0]) if size is None else u

    def normal(self, loc=0.0, scale=1.0, size: int | None = None):
        """Normally distributed numbers."""
        n = 1 if size is None else size
        u = self._uniform(2 * n)
        z = ndtri((np.floor(134217728 * u[0::2]) + u[1::2]) / 134217728)
        x = loc + scale * z
        return float(x[0]) if size is None else x

    def _index(self, n: int) -> int:
        bits = math.ceil(math.log2(n)) if n > 1 else 0
        while True:
            v = 0
            for _ in range(bits // 16 + 1):
                v = 65536 * v + int(self._uniform(1)[0] * 65536)
            v &= (1 << bits) - 1
            if v < n:
                return v

    def choice(self, a, size: int | None = None, replace: bool = True, p=None):
        """Draw from a (or from 0, 1, ..., a - 1 when a is a whole number)."""
        values = np.arange(a) if isinstance(a, (int, np.integer)) else np.asarray(a)
        n, k = len(values), 1 if size is None else int(size)
        if p is not None:
            if not replace and k > 1:
                raise NotImplementedError("weighted sampling without replacement")
            order = _descending(p)
            edges = np.cumsum(np.asarray(p, dtype=float)[order])[:-1]
            picked = order[np.searchsorted(edges, self._uniform(k), side="left")]
        elif replace:
            picked = np.array([self._index(n) for _ in range(k)], dtype=int)
        else:
            pool, picked = np.arange(n), np.empty(k, dtype=int)
            for i in range(k):
                j = self._index(n - i)
                picked[i] = pool[j]
                pool[j] = pool[n - i - 1]
        out = values[picked]
        return out[0] if size is None else out


def _descending(p) -> np.ndarray:
    """Order of p from largest to smallest, breaking ties as R's heap sort does."""
    a, ib, n = [0.0, *map(float, p)], [0, *range(len(p))], len(p)
    if n <= 1:
        return np.arange(n)
    left, ir = (n >> 1) + 1, n
    while True:
        if left > 1:
            left -= 1
            ra, ii = a[left], ib[left]
        else:
            ra, ii = a[ir], ib[ir]
            a[ir], ib[ir] = a[1], ib[1]
            ir -= 1
            if ir == 1:
                a[1], ib[1] = ra, ii
                return np.array(ib[1:])
        i, j = left, left << 1
        while j <= ir:
            if j < ir and a[j] > a[j + 1]:
                j += 1
            if ra > a[j]:
                a[i], ib[i] = a[j], ib[j]
                i, j = j, j + j
            else:
                j = ir + 1
        a[i], ib[i] = ra, ii


def book_rng(seed: int) -> BookRNG:
    return BookRNG(seed)


@dataclass
class PropTest:
    estimate: tuple[float, ...]
    statistic: float
    pvalue: float
    ci: tuple[float, float]


def prop_test(x, n, p: float | None = None, level: float = 0.95) -> PropTest:
    """Test proportions using the normal approximation with a continuity correction.

    One group:  prop_test(80, 120, p=0.60). The interval is a Wilson interval.
    Two groups: prop_test([500, 505], [44925, 44910]). The interval is for p1 - p2.
    """
    x, n = np.atleast_1d(np.asarray(x, float)), np.atleast_1d(np.asarray(n, float))
    est, z = x / n, stats.norm.ppf(1 - (1 - level) / 2)
    if len(x) == 1:
        p = 0.5 if p is None else p
        gap = abs(x[0] - n[0] * p)
        stat = (gap - min(0.5, gap)) ** 2 / (n[0] * p * (1 - p))
        interval = stats.binomtest(int(x[0]), int(n[0])).proportion_ci(level, method="wilsoncc")
        ci = (float(interval.low), float(interval.high))
    else:
        stat = stats.chi2_contingency(np.array([x, n - x]), correction=True).statistic
        diff = est[0] - est[1]
        correction = min(0.5, abs(diff) / (1 / n).sum()) * (1 / n).sum()
        margin = z * math.sqrt((est * (1 - est) / n).sum()) + correction
        ci = (float(max(diff - margin, -1)), float(min(diff + margin, 1)))
    return PropTest(tuple(map(float, est)), float(stat), float(stats.chi2.sf(stat, 1)), ci)
