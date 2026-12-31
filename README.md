# Shorter intervals for progression-free sets

**388 explicit constructions** improve the corresponding upper bounds in [Jarosław Wróblewski’s nonaveraging table](https://www.math.uni.wroc.pl/~jwr/non-ave/BEST.TXT) as retrieved on 31 December 2026. Prepared by [Dispher1343](https://github.com/Dispher1343).

For a given k, how short an interval [1,N] can contain k distinct integers with no three in arithmetic progression? Each witness proves only an **upper bound** on the minimum N. It does not establish a minimum or priority over other work.

| k | Reference | First pass | Final |
|---:|---:|---:|---:|
| 193 | 2178 | 2140 | 2067 |
| 194 | 2192 | 2141 | 2073 |
| 195 | 2211 | 2178 | 2110 |
| 645 | 13147 | 12976 | 11624 |

The first pass improved 356 of the 1,024 rows. A second pass shortened 201 of our own constructions, including 169 of those 356 and 32 further rows. That makes **388**, not 557. We did not improve the 192-element entry (2041).

## Verify without a search

Run `python -B verify.py` with Python 3.10+ and no third-party packages. To compare against the original archive, add the path to an unmodified `BEST.TXT` as the first argument. The verifier checks the snapshot digest before comparing. [comparison.csv](comparison.csv) and [sets.txt](sets.txt) contain only the improved sizes, in order; the first field on each text line gives the bound, followed by the integers.

## Construction

We used windows and modular sets from [the archive](https://www.math.uni.wroc.pl/~jwr/non-ave/), combined unequal fibres, then recombined and repaired near-best sets. For instance, let S be Gavin Theobald’s 24-element set modulo 148 in [DATABASE.TXT](https://www.math.uni.wroc.pl/~jwr/non-ave/DATABASE.TXT). Our 194-element set is {1,2073} together with all 1 + ((s+128) mod 148) + 148t for s in S and t in {0,1,3,4,9,10,12,13}.

[search.py](search.py) demonstrates the endpoint-mask joining step on the released sets. For a left block A and a right block D+B, cross-block progressions forbid shifts D in (2A−A−B) or (A−2B+B), where 2A doubles each element. Run `python -B search.py` for a small deterministic sample. It does not reproduce the full randomized search or overwrite the witnesses.

Credit to Wróblewski and all contributors to the [original methods](https://www.math.uni.wroc.pl/~jwr/non-ave/methods.htm). See [attribution](NOTICE.md) for AI assistance and reuse information.
