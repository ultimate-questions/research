"""Extract the two tables that calc/first_name_age_rate.py embeds.

Input: the R package babynames 1.0.1 as built by conda-forge
(r-babynames-1.0.1-r41hc72bb7e_1.tar.bz2), files data/Rdata.rdb and .rdx, read
with the Python package rdata. Usage: python calc/extract/first_name_tables.py DIR > tables.json
Not run by the ledger's tools. Needs numpy, pandas and rdata.
"""
import json, sys, zlib, warnings
import numpy as np, pandas as pd, rdata
warnings.simplefilter("ignore")
base = sys.argv[1] + "/Rdata"
conv = lambda b: rdata.conversion.convert(rdata.parser.parse_data(b))
raw = open(base + ".rdb", "rb").read()


def load(key):
    off, size = map(int, index[key])
    chunk = raw[off:off + size]
    if chunk[4:5] == b"Z":
        import lzma
        filt = [{"id": lzma.FILTER_LZMA2, "preset": 9}]
        return conv(lzma.LZMADecompressor(format=lzma.FORMAT_RAW, filters=filt).decompress(chunk[5:]))
    if chunk[4:5] == b"2":
        import bz2
        return conv(bz2.decompress(chunk[5:]))
    return conv(zlib.decompress(chunk[4:]))


index = conv(zlib.decompress(open(base + ".rdx", "rb").read(), 47))["variables"]
names, life, births = load("babynames"), load("lifetables"), load("births")
born = dict(zip(births["year"].astype(int), births["births"].astype(float)))
years = np.arange(1890, 1995)
out = {}
for sex in "FM":
    tab = {}
    for y, g in life[life["sex"] == sex].groupby("year"):
        # One dx is missing in the package. Survivors times death rate fills it.
        dx = g["dx"].fillna((g["lx"] * g["qx"]).round())
        tab[int(y)] = {int(a): int(d) for a, d in zip(g["x"], dx)}
    deaths = {c: [tab[c].get(a, 0) for a in range(0, 120)] for c in range(1900, 2000, 10)}
    x = names[(names["sex"] == sex) & names["year"].between(1890, 1994)]
    code, uniq = pd.factorize(x["name"])
    share = np.zeros((len(uniq), len(years)))
    share[code, x["year"].astype(int).values - 1890] = x["prop"].values
    # Bearers of each name by year: share of listed names times half of all births.
    # Before 1909 no birth total is given and the total of 1909 stands in.
    w = share / share.sum(0) * np.array([born.get(y, born[1909]) / 2 for y in years])
    # Weight by dying in 1990-2014 at 20 or over.
    die = np.array([sum(deaths[max(1900, y // 10 * 10)][d - y] for d in range(1990, 2015)
                        if 20 <= d - y <= 119) for y in years]) / 1e5
    w = w * die
    dec = years // 10 * 10
    decs = np.unique(dec)
    guess = np.stack([w[:, dec == d].sum(1) for d in decs], 1).argmax(1)
    mat = np.stack([w[guess == i].sum(0) for i in range(len(decs))])
    out[sex] = {"guess_by_year": np.rint(mat / mat.sum() * 1e6).astype(int).tolist(),
                "deaths": {str(c): v[:120] for c, v in deaths.items()}, "names": len(uniq)}
print(json.dumps(out))
