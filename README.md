# highq-quantum-code-records

50 pure high-alphabet quantum stabilizer codes `[[n, k, d]]_q` across the three largest non-binary alphabets in Markus Grassl's `codetables.de` quantum tables:

- **Quinary (`q = 5`, `codetables.de/QECC?q=25`, `GF(25)`):** `32` direct pure codes (`19 <= n <= 98`, `5 <= d <= 9`) yielding `79` live-improved cells (`57` Set A, `22` Set B, including `2` Set B optimal closures).
- **Septenary (`q = 7`, `codetables.de/QECC?q=49`, `GF(49)`):** `9` direct pure codes (`13 <= n <= 38`, `6 <= d <= 9`) yielding `19` live-improved cells (`12` Set A, `7` Set B, including `1` Set B optimal QMDS closure).
- **Octonary (`q = 8`, `codetables.de/QECC?q=64`, `GF(64)`):** `9` direct pure codes (`14 <= n <= 91`, `7 <= d <= 8`) yielding `21` live-improved cells (`10` Set A, `11` Set B, including `2` Set A optimal QMDS closures).

Across all three alphabets combined, under standard propagation rules up to the `codetables.de` length limit `n <= 100`, these `50` direct pure codes (`36` Set A, `14` Set B) strictly improve `119` cells (`79` Set A, `40` Set B) of the live `codetables.de` tables as checked on 2026-12-08. Every improved cell was queried individually at `https://www.codetables.de/QECC/QECC.php?q=<q^2>&n=<n>&k=<k>` (`q^2 in {25, 49, 64}`) on 2026-12-08 and satisfies `d_lb_live < d_new <= d_ub_live` with zero upper-bound violations.

| Alphabet | Field | Direct codes (Set A / Set B) | Live cells (Set A / Set B) | Optimal closures (Set A / Set B) | Zero-sym CPU cross-checks |
| --- | --- | --- | --- | --- | --- |
| `q = 5` (quinary) | `GF(25)` | `32` (`25` / `7`) | `79` (`57` / `22`) | `2` (`0` / `2`) | `8` |
| `q = 7` (septenary) | `GF(49)` | `9` (`6` / `3`) | `19` (`12` / `7`) | `1` (`0` / `1`) | `1` |
| `q = 8` (octonary) | `GF(64)` | `9` (`5` / `4`) | `21` (`10` / `11`) | `2` (`2` / `0`) | `1` |
| **Total** | **`GF(25, 49, 64)`** | **`50` (`36` / `14`)** | **`119` (`79` / `40`)** | **`5` (`2` / `3`)** | **`10`** |

## Optimal cells closed (5 cells: 2 Set A, 3 Set B)

Five cells meet the live `codetables.de` upper bound (`d_new = d_ub_live`):

### Set A optimal closures (not matched in checked 2024-2026 releases)

- **`[[14, 2, 7]]_8`** ([`codes/gf64/octonary_14_2_7.json`](codes/gf64/octonary_14_2_7.json)): raises live `[6, 7]` (last modified 2015-02-09) to optimal QMDS `7`. Pure `GF(64)`-linear quasi-cyclic Hermitian code (`m=2, L=7, e=0, gamma=1, ngen=1`), independently cross-checked without shift symmetry assumptions.
- **`[[13, 3, 6]]_8`** (derived by 1-step pure puncturing of `[[14, 2, 7]]_8`): raises live `[5, 6]` (last modified 2015-02-09) to optimal QMDS `6`.

### Set B optimal closures (independently certified here; matched in late-2026 public releases)

- **`[[38, 28, 5]]_5`** ([`codes/gf25/quinary_38_28_5.json`](codes/gf25/quinary_38_28_5.json)): raises live `[4, 5]` (last modified 2014-10-16) to optimal `5`. Pure `GF(25)`-linear bordered quasi-cyclic Hermitian code (`m=3, L=12, e=2, gamma=1, beta=c, ngen=1`), independently cross-checked without shift symmetry assumptions. Matched in `omar7550/stabilizer-codetables-records` (`q5/`).
- **`[[39, 29, 5]]_5`** ([`codes/gf25/quinary_39_29_5.json`](codes/gf25/quinary_39_29_5.json)): raises live `[4, 5]` (last modified 2014-10-16) to optimal `5`. Pure `GF(25)`-linear quasi-cyclic Hermitian code (`m=3, L=13, e=0, gamma=1, ngen=1`), independently cross-checked without shift symmetry assumptions. Matched in `omar7550/stabilizer-codetables-records` (`q5/`).
- **`[[13, 3, 6]]_7`** ([`codes/gf49/septenary_13_3_6.json`](codes/gf49/septenary_13_3_6.json)): raises live `[5, 6]` (last modified 2014-10-23) to optimal QMDS `6`. Pure `GF(49)`-linear bordered quasi-cyclic Hermitian code (`m=2, L=6, e=1, gamma=1, beta=1, ngen=1`), independently cross-checked without shift symmetry assumptions. Matched in `omar7550/stabilizer-codetables-records` (`q7/`).

### Note on QMDS existence literature (`n <= q^2 + 1`, `d <= q + 1`)

The three optimal cells `[[13, 3, 6]]_7`, `[[14, 2, 7]]_8`, and `[[13, 3, 6]]_8` saturate the quantum Singleton bound `n - k = 2(d - 1)` with `n <= q^2 + 1` and `d <= q + 1`. Extensive QMDS existence families with `n <= q^2 + 1` and `d <= q + 1` have been established in the coding-theory literature via Hermitian self-orthogonal generalized Reed-Solomon (GRS) codes and their truncations (including Jin and Xing, *IEEE Trans. Inf. Theory* 60(5):2921-2925, 2014; Grassl and Roetteler, *ISIT 2015*, `arXiv:1502.05267`; Fang and Fu, *Finite Fields Appl.* 53:85-98, 2018 and *IEEE Trans. Inf. Theory* 65(12):7840-7847, 2019; Ball, *Des. Codes Cryptogr.* 89:811-821, 2021, `arXiv:1907.04391`). However, Ball and Vilar (*IEEE Trans. Inf. Theory* 68(6):3796-3805, 2022, `arXiv:2106.10180`) proved that for `ceil(q / 2) <= d - 1 <= q - 1`, any Hermitian self-orthogonal truncated GRS code over `GF(q^2)` yielding a `[[n, n - 2d + 2, d]]_q` QMDS code satisfies the necessary length lower bound `n >= (q + 1)(d - 1 - (q - 1) / 2)` for odd `q` and `n >= q(d - q / 2)` for even `q`. This necessary truncated-GRS length threshold equals `n >= 16` for `(q=7, d=6)`, `n >= 24` for `(q=8, d=7)`, and `n >= 16` for `(q=8, d=6)`. All three optimal QMDS parameters here (`n = 13 < 16` for `q = 7`; `n = 14 < 24` and `n = 13 < 16` for `q = 8`) lie strictly below this truncated-GRS threshold, were not produced by the GRS puncture-code or self-dual shortening constructions of Grassl and Roetteler (`arXiv:1502.05267`), and remain open on live `codetables.de`. They are realized here by explicit non-GRS Hermitian quasi-cyclic / bordered quasi-cyclic certificates (with `[[13, 3, 6]]_7` classified in Set B due to `omar7550-2026-q7`, and `[[14, 2, 7]]_8`, `[[13, 3, 6]]_8` classified in Set A relative to checked public sources; paywalled or unindexed non-GRS QMDS constructions cannot be excluded).

## Comparison with 2024-2026 preprints and public releases

All `119` live-improved cells in `IMPROVEMENTS.csv` were cross-checked against 2024-2026 arXiv preprints and public GitHub/Zenodo releases reporting `q in {5, 7, 8}` stabilizer code improvements not yet merged into `codetables.de`, closing every prior-art source under pure puncturing, subcode, and extension:

- K. Hashimoto, `ramuza0113-sketch/qecc-codetables-2026` (v1.2.1, Nov 2026; Zenodo `10.5281/zenodo.24617669` and `10.5281/zenodo.24624905`; across `q in {5, 7, 8}`: `355` direct pure parents yielding `1,585` full-closure cells = `355` direct + `1,230` propagated, specifically: `q = 5` has `42` direct + `51` propagated = `93` full-closure cells and `73` pure-closure cells with `2` optimal closures; `q = 7` has `98` direct + `351` propagated = `449` full-closure cells and `379` pure-closure cells with `0` optimal closures; `q = 8` has `215` direct + `828` propagated = `1,043` full-closure cells and `941` pure-closure cells with `1` optimal closure).
- `omar7550/stabilizer-codetables-records` (Dec 2026): `q5/` (`9` certified records, `5` exact-optimal, including `[[29, 13, 7]]_5`, `[[30, 14, 7]]_5`, `[[38, 28, 5]]_5`, `[[39, 29, 5]]_5`), `q7/` (`8` certified records, `7` exact-optimal, including `[[13, 3, 6]]_7` and `[[23, 9, 7]]_7`), and `q8/` (`14` exact-optimal records at `71 <= n <= 83`, `d in {5, 6}`).
- A. Canli, `arhancanli/quantavane-records` (`data/records.csv`, Nov-Dec 2026): `2` rows for `q = 5` (`[[70, 42, 9]]_5`, `[[80, 48, 10]]_5`), `1` row for `q = 7` (`[[53, 23, 11]]_7`), and `70` rows for `q = 8` (`45 <= n <= 100`, `7 <= d <= 13`, including `[[93, 73, 7]]_8`).
- `mizopl/clss-quantum-ame-mds` (v1.0.0, 2026): `[[13, 1, 7]]_5` and AME states `[[15, 0, 8]]_7`, `[[15, 0, 8]]_8`, `[[17, 0, 9]]_8` (`0` overlaps with our `119` cells).
- B. Sanchez, `Brsanch/certbounds` (Dec 2026; Zenodo `10.5281/zenodo.24740076`): v1 cells and claims cover `q in {2, 3, 4}`, `n <= 30` only (`0` entries for `q in {5, 7, 8}`).
- T. Bag, H. Q. Dinh, and D. Panario, `arXiv:2412.13613v3` (Nov 2026; quasi-twisted codes for `q in {3, 5, 7}`: conservatively treating its parameters under propagation, where purity is explicitly claimed for constructions H12/H13, matches `7` propagated cells for `q = 5` and `1` propagated cell for `q = 7`, `0` for `q = 8`).
- M. Cao and K. Zhou, `arXiv:2606.14253v1` (Jun 2026; matrix-product quantum codes and qLRCs over `GF(q^2)` for `q in {3, 4, 5, 7, 8}`: `0` overlaps with our `119` cells).
- L. Lu, R. Yang, Y. Liu, Q. Fu, and G. Guo, `arXiv:2607.12242v3` (Oct 2026; `q in {2, 3, 4}` only: `0` overlaps).
- M. F. Ezerman, M. Grassl, S. Ling, F. Ozbudak, and B. Ozkaya, `arXiv:2405.15057v2` / *IEEE Trans. Inf. Theory* 71(1):499-517 (2025; merged into `codetables.de` in May 2024: `0` overlaps above live `codetables.de`).
- Additional 2024-2026 arXiv preprints checked with `0` overlaps on our `119` cells: `arXiv:2410.17280v1`, `arXiv:2501.17010v1`, `arXiv:2503.13069v1`, `arXiv:2512.16482v1`, `arXiv:2512.17128v1` (entanglement-assisted codes), `arXiv:2606.22069v1`, `arXiv:2608.21852v1`, `arXiv:2609.22503v1`, and `arXiv:2611.31953v1`.

This splits the `119` live-improved cells in `IMPROVEMENTS.csv` into two disjoint sets:

- **Set A (`79` cells, `36` direct codes, including `2` optimal QMDS closures):** strictly above live `codetables.de` and not matched or implied by any of the checked open-access sources listed above (under pure puncturing, subcode, and extension):
  - **`q = 5` (`57` cells, `25` direct codes):** `[[20, 4, 8]]_5`, `[[24, 4, 9]]_5`, `[[30, 12, 8]]_5`, `[[36, 14, 9]]_5`, `[[37, 17, 8]]_5`, `[[43, 23, 8]]_5`, `[[58, 36, 8]]_5`, `[[70, 50, 7]]_5`, `[[72, 52, 7]]_5`, `[[73, 53, 7]]_5`, `[[74, 54, 7]]_5`, `[[75, 51, 8]]_5`, `[[80, 56, 8]]_5`, `[[80, 60, 7]]_5`, `[[81, 57, 8]]_5`, `[[81, 61, 7]]_5`, `[[82, 58, 8]]_5`, `[[82, 62, 7]]_5`, `[[84, 60, 8]]_5`, `[[84, 64, 7]]_5`, `[[85, 61, 8]]_5`, `[[86, 66, 7]]_5`, `[[96, 74, 7]]_5`, `[[97, 75, 7]]_5`, and `[[98, 76, 7]]_5`, together with `32` propagated cells.
  - **`q = 7` (`12` cells, `6` direct codes):** `[[20, 2, 9]]_7`, `[[21, 5, 8]]_7`, `[[24, 8, 8]]_7`, `[[33, 15, 8]]_7`, `[[35, 17, 8]]_7`, and `[[38, 20, 8]]_7`, together with `6` propagated cells.
  - **`q = 8` (`10` cells, `5` direct codes):** optimal QMDS `[[14, 2, 7]]_8` (and its 1-step pure-punctured optimal closure `[[13, 3, 6]]_8`), `[[20, 4, 8]]_8`, `[[24, 8, 8]]_8`, `[[25, 9, 8]]_8`, and `[[26, 10, 8]]_8`, together with `4` additional propagated cells (`5` propagated total).
- **Set B (`40` cells, `14` direct codes, including `3` optimal closures):** strictly above live `codetables.de` and independently constructed and certified here as pure Hermitian quasi-cyclic, quasi-twisted, or bordered codes, but matched or implied by 2024-2026 preprints or public releases not yet merged into `codetables.de`:
  - **`q = 5` (`22` cells, `7` direct codes):** `Hashimoto2026-v1.2.1` matches `14` cells (`3` direct: `[[19, 7, 6]]_5`, `[[27, 11, 7]]_5`, `[[83, 61, 7]]_5`; `11` propagated, with `(84, 61)`, `(84, 62)`, `(85, 62)` also in `arXiv:2412.13613v3`); `omar7550-2026-q5` matches `6` cells (`4` direct: `[[29, 13, 7]]_5`, `[[30, 14, 7]]_5`, optimal `[[38, 28, 5]]_5`, optimal `[[39, 29, 5]]_5`; `2` propagated `(30, 13)` and `(31, 14)`, both also implied by `arXiv:2412.13613v3`); `arXiv:2412.13613v3` matches `7` propagated cells in total (`(31, 12)` and `(72, 51)` uniquely, plus the `5` overlaps noted above).
  - **`q = 7` (`7` cells, `3` direct codes):** `Hashimoto2026-v1.2.1` matches `5` cells (`2` direct: `[[21, 7, 7]]_7`, `[[22, 8, 7]]_7`; `3` propagated `(22, 7)`, `(23, 8)`, `(38, 19)`); `omar7550-2026-q7` matches `3` cells (`1` direct: optimal `[[13, 3, 6]]_7`; `2` propagated `(23, 9)` and overlapping `(23, 8)`); `arXiv:2412.13613v3` matches `1` propagated cell (`(38, 19)`, overlapping Hashimoto).
  - **`q = 8` (`11` cells, `4` direct codes):** `Hashimoto2026-v1.2.1` matches all `11` cells (`4` direct: `[[19, 3, 8]]_8`, `[[79, 61, 7]]_8`, `[[80, 62, 7]]_8`, `[[91, 73, 7]]_8`; `7` propagated, noting that Hashimoto's closure reaches `d = 8` on cell `(94, 73)` versus our `d = 7`), with `(93, 73)` and `(94, 73)` also matched by `quantavane-2026` (`[[93, 73, 7]]_8` and its 1-step extension).

This comparison reflects only the public open-access sources located and checked as of 2026-12-08 and cannot exclude paywalled journal articles without public parameter tables, unpublished submissions, or unindexed constructions.

## Conventions and file format

Each certificate `codes/gf25/quinary_<n>_<k>_<d>.json`, `codes/gf49/septenary_<n>_<k>_<d>.json`, or `codes/gf64/octonary_<n>_<k>_<d>.json` specifies a Hermitian self-orthogonal `GF(q^2)`-linear code `C` of length `n` and `GF(q^2)`-dimension `r_{q^2} = (n - k) / 2`, corresponding to a pure `[[n, k, d]]_q` stabilizer code with `r = n - k = 2 * r_{q^2}` stabilizer rows over `GF(q)`.

### Field, Hermitian, and `GF(q)`-symplectic conventions

1. **Quinary (`q = 5`, `GF(25)`):**
   - `GF(25) = GF(5)[a] / (a^2 + 4a + 2)` (`a^2 = a + 3`, primitive element `a` of order `24`). Elements `c_0 + c_1*a` (`c_0, c_1 in GF(5)`) are encoded as integers `c_0 + 5*c_1 in {0, ..., 24}` and written using the 25-character alphabet `"0123456789abcdefghijklmno"`.
   - Hermitian conjugation is `conj(x) = x^5` (`a^5 = 1 + 4a`). The `6` Hermitian-unitary elements (`x * x^5 = 1`) are `{a^(4j) : 0 <= j < 6} = {1, 12, 11, 4, 18, 19}`, encoded as `{"1", "c", "b", "4", "i", "j"}`.
   - Symplectic equivalence over `GF(5)`: writing `u = x + z*a`, `v = x' + z'*a` (`x, z, x', z' in GF(5)`), the `a`-coefficient of `u * conj(v)` equals `z*x' - x*z' (mod 5)`. Expanding each `GF(25)` row `g` of `G` into `{g, a*g}` yields an `(n - k) x 2n` matrix `[H_X | H_Z]` over `GF(5)` satisfying `H_X H_Z^T - H_Z H_X^T = 0 (mod 5)` and `rank_{GF(5)}([H_X | H_Z]) = n - k`.
2. **Septenary (`q = 7`, `GF(49)`):**
   - `GF(49) = GF(7)[a] / (a^2 + 6a + 3)` (`a^2 = a + 4`, primitive element `a` of order `48`). Elements `c_0 + c_1*a` (`c_0, c_1 in GF(7)`) are encoded as integers `c_0 + 7*c_1 in {0, ..., 48}` and written using the 49-character alphabet `"0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLM"`.
   - Hermitian conjugation is `conj(x) = x^7` (`a^7 = 1 + 6a`). The `8` Hermitian-unitary elements (`x * x^7 = 1`) are `{a^(6j) : 0 <= j < 8} = {1, 18, 46, 15, 6, 38, 10, 41}`, encoded as `{"1", "i", "K", "f", "6", "C", "a", "F"}`.
   - Symplectic equivalence over `GF(7)`: writing `u = x + z*a`, `v = x' + z'*a` (`x, z, x', z' in GF(7)`), the `a`-coefficient of `u * conj(v)` equals `z*x' - x*z' (mod 7)`. Expanding each `GF(49)` row `g` of `G` into `{g, a*g}` yields an `(n - k) x 2n` matrix `[H_X | H_Z]` over `GF(7)` satisfying `H_X H_Z^T - H_Z H_X^T = 0 (mod 7)` and `rank_{GF(7)}([H_X | H_Z]) = n - k`.
3. **Octonary (`q = 8`, `GF(64)`):**
   - `GF(64) = GF(2)[a] / (a^6 + a^4 + a^3 + a + 1)` (polynomial `0x5b`, primitive element `a = 2` of order `63`). Elements `sum_{i=0}^5 c_i a^i` (`c_i in GF(2)`) are encoded as integers `sum_{i=0}^5 c_i 2^i in {0, ..., 63}` and written using the 64-character alphabet `"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"`.
   - Hermitian conjugation is `conj(x) = x^8`. The `9` Hermitian-unitary elements (`x * x^8 = 1`) are `{a^(7j) : 0 <= j < 9} = {1, 54, 18, 14, 51, 17, 15, 5, 3}`, encoded as `{"1", "s", "I", "E", "p", "H", "F", "5", "3"}`.
   - Symplectic equivalence over `GF(8)`: the fixed subfield `GF(8) = {x in GF(64) : x^8 = x} = GF(2)[w] / (w^3 + w + 1)` embeds via `w = a^9 = 53 = 0x35`. Every `u in GF(64)` decomposes uniquely in the `GF(8)`-basis `{1, a}` as `u = x + z*a` with `x, z in GF(8)`. Since `a + a^8 = w != 0`, `Tr_{64/8}(u * conj(v)) = w * (x*z' + z*x')` in `GF(8)`. Expanding each `GF(64)` row `g` of `G` into `{g, a*g}` yields an `(n - k) x 2n` matrix `[H_X | H_Z]` over `GF(8)` satisfying `H_X H_Z^T + H_Z H_X^T = 0` over `GF(8)` (identical to `H_X H_Z^T - H_Z H_X^T = 0` in characteristic `2`) and `rank_{GF(8)}([H_X | H_Z]) = n - k`.

### Unified certificate JSON schema

- `n`, `k`, `d`, `q`, `field`, `primitive_poly`, `hermitian_conjugation`, `alphabet`, `pure`: parameters and explicit field specification.
- `G`: list of `(n - k) / 2` strings of length `n` over `alphabet` in canonical reduced row echelon form over `GF(q^2)`; character `j` (`0 <= j < n`) corresponds to qudit coordinate `j`.
- `generators`: list of `ngen` generators (`1` for all `50` certificates in this release), each given as `m` strings of length `L` over `alphabet` representing polynomials of degree `< L` in `GF(q^2)[x] / (x^L - gamma)` (character `j` is the coefficient of `x^j`), where `gamma` is Hermitian-unitary (`gamma * gamma^q = 1`).
- Block coordinates occupy indices `0 .. m*L - 1` (`m` blocks of length `L`, `m*L + e = n`):
  - For `e = 0`, `beta` is `null` and the shift automorphism `T` applies one `gamma`-constacyclic shift `v(x) -> x * v(x) mod (x^L - gamma)` to each block.
  - For `e = 1`, unitary `beta` satisfies `beta^L = gamma` in `GF(q^2)`. Generator 0 at shift step `s` (`0 <= s < L`) carries border entry `beta^s` at coordinate `m*L` (generator 1, when `ngen = 2`, carries `0`), and `T` multiplies coordinate `m*L` by `beta`.
  - For `e = 2`, `L` is even and unitary `beta` satisfies `beta^(L/2) = gamma` in `GF(q^2)`. Generator 0 at shift step `s` carries `(beta^(s//2), 0)` for even `s` and `(0, beta^(s//2))` for odd `s` at coordinates `(m*L, m*L + 1)`, and `T` maps `(v_{mL}, v_{mL+1}) -> (beta * v_{mL+1}, v_{mL})`.
- `witness` and `witness_weight`: explicit weight-`d` logical vector `v in C^{perp_H} \ C`.
- `prover_method` and `zero_sym_crosscheck`: exact distance-prover mode and whether an independent symmetry-free verifier also proved full pure distance `d` directly from `G`.

## Propagation rules

`IMPROVEMENTS.csv` records all `119` live-improved cells (`n <= 100`, the maximum length in `codetables.de/QECC` for `q in {5, 7, 8}`) derived from the `50` pure direct codes using Ketkar, Klappenecker, Kumar, and Sarvepalli (`arXiv:quant-ph/0508070v2`, Lemmas 69-71; *IEEE Trans. Inf. Theory* 52(11):4892-4914, 2006):

1. Pure puncturing: a pure `[[n, k, d]]_q` code (`d >= 2`, `n - k >= 2`) gives a pure `[[n - 1, k + 1, d - 1]]_q` code.
2. Subcode: a pure `[[n, k, d]]_q` code (`k >= 1`) gives a pure `[[n, k - 1, d]]_q` code (and any `[[n, k, d]]_q` code with `k >= 2` gives `[[n, k - 1, d]]_q`).
3. Extension: any `[[n, k, d]]_q` code with `k >= 1` gives an (impure) `[[n + 1, k, d]]_q` code.

Purity is tracked strictly during propagation: pure puncturing is applied only to pure codes and never after extension.

## Method and distance certification

Candidates were searched over Hermitian self-orthogonal `GF(q^2)`-linear quasi-cyclic, `gamma`-constacyclic quasi-twisted, and bordered (`e in {1, 2}`) codes, pre-filtered by `GF(q^2)` information-set decoding (ISD), and then certified to exact minimum distance `d`:

- Lower bound (`d_pure >= d`): exact lossless shift-quotient meet-in-the-middle search over `C^{perp_H}` (61-bit base-25 syndrome keys over `GF(25)` for `r_{25} <= 13`, 62-bit base-49 syndrome keys over `GF(49)` for `r_{49} <= 11`, and 60-bit XOR syndrome keys over `GF(64)` for `r_{64} <= 10`), using standard shift-quotient MITM (`d <= 7`, and `d = 8` for `GF(25)` with `n <= 90` or `GF(49)` with `n <= 58`) and exact split-point shift-quotient MITM (`d = 9` for `GF(25)` and `GF(49)`, and `d in {7, 8}` for `GF(64)`). In every case, a canonical anchor coordinate with scalar `1` is fixed via `T(C) = C` and `GF(q^2)`-linearity, border-only vectors are enumerated explicitly, and zero nonzero elements of `C^{perp_H}` of Hamming weight `<= d - 1` exist (so every code is pure with zero degenerate hits).
- Upper bound (`d_min <= d`): each JSON includes an explicit weight-`d` logical vector `witness` in `C^{perp_H} \ C`.
- Independent zero-symmetry cross-checks: `10` of the `50` direct codes (`zero_sym_crosscheck: true`: `8` over `GF(25)`, `1` over `GF(49)`, and `1` over `GF(64)`, covering all `4` direct optimal closures `[[38, 28, 5]]_5`, `[[39, 29, 5]]_5`, `[[13, 3, 6]]_7`, and `[[14, 2, 7]]_8`, plus `[[19, 7, 6]]_5`, `[[20, 4, 8]]_5`, `[[27, 11, 7]]_5`, `[[29, 13, 7]]_5`, `[[30, 12, 8]]_5`, and `[[30, 14, 7]]_5`) were independently proved to full pure distance `d` by a separate `GF(q^2)` meet-in-the-middle verifier operating directly on the generator matrix `G`, without assuming shift symmetry.

## Verification

Run the zero-dependency Python 3 standard-library verifier across all three fields:

```sh
python3 verify.py codes/
```

Run the built-in positive and negative self-tests across all three fields (`GF(25)`, `GF(49)`, and `GF(64)`, testing field metadata mismatches, corrupted entries, non-Hermitian rows, deficient rank, invalid shift automorphisms, corrupted generators, witnesses inside `C`, non-orthogonal witnesses, and wrong witness weights):

```sh
python3 verify.py --selftest codes/
```

For each of the `50` JSON files, `verify.py` independently checks all algebraic properties and the weight-`d` upper-bound witness (note that `verify.py` does not re-run the exhaustive minimum-distance lower-bound search over `C^{perp_H}`, which is documented in the preceding section):

1. Exact field metadata (`q`, `field`, `primitive_poly`, `hermitian_conjugation`, `alphabet`), matrix dimensions `(n - k) / 2` rows by `n` columns, entry bounds inside the field alphabet, and canonical RREF form of `G`.
2. Exact Hermitian self-orthogonality `G * G^H = 0` over `GF(q^2)` (`x^H = x^q`) and exact `GF(q^2)` rank `rank_{GF(q^2)}(G) = (n - k) / 2`.
3. Explicit `GF(q)`-symplectic `[H_X | H_Z]` equivalence: `H_X H_Z^T - H_Z H_X^T = 0` over `GF(q)` and `rank_{GF(q)}([H_X | H_Z]) = n - k`.
4. Exact shift automorphism `T(C) = C` matching `gamma`, `e`, and `beta` (including unitarity of `gamma` and `beta`, `beta^L = gamma` for `e = 1`, and even `L` with `beta^(L/2) = gamma` for `e = 2`).
5. Exact consistency between `generators` and `G` by rebuilding the `GF(q^2)` code rowspace from the generator polynomials.
6. Explicit tight weight-`d` logical witness `v in GF(q^2)^n`: exact Hamming weight `d`, Hermitian orthogonal to every row of `G` (and `GF(q)`-symplectic orthogonal to every row of `[H_X | H_Z]`), and strictly outside `rowspace_{GF(q^2)}(G)`.

Checksums for all tracked repository files are in `SHA256SUMS`:

```sh
sha256sum -c SHA256SUMS
```

## Direct codes (50 pure codes, checked live 2026-12-08)

### Quinary `q = 5` over `GF(25)` (32 pure codes: 25 Set A, 7 Set B)

| Code | Live `codetables.de` | 2026 status | Structure (`m, L, e, gamma, beta, ngen`) | Prover | Zero-sym CPU | File |
| --- | --- | --- | --- | --- | --- | --- |
| `[[19, 7, 6]]_5` | `[5, 7]` | Set B (Hashimoto2026) | `m=3, L=6, e=1, g=1, b=1, ng=1` | MITM | yes | [`quinary_19_7_6.json`](codes/gf25/quinary_19_7_6.json) |
| `[[20, 4, 8]]_5` | `[7, 9]` | Set A | `m=2, L=10, e=0, g=1, b=-, ng=1` | MITM | yes | [`quinary_20_4_8.json`](codes/gf25/quinary_20_4_8.json) |
| `[[24, 4, 9]]_5` | `[8, 11]` | Set A | `m=2, L=12, e=0, g=4, b=-, ng=1` | Split MITM | no | [`quinary_24_4_9.json`](codes/gf25/quinary_24_4_9.json) |
| `[[27, 11, 7]]_5` | `[6, 9]` | Set B (Hashimoto2026) | `m=3, L=9, e=0, g=1, b=-, ng=1` | MITM | yes | [`quinary_27_11_7.json`](codes/gf25/quinary_27_11_7.json) |
| `[[29, 13, 7]]_5` | `[6, 9]` | Set B (omar7550-2026) | `m=2, L=14, e=1, g=1, b=1, ng=1` | MITM | yes | [`quinary_29_13_7.json`](codes/gf25/quinary_29_13_7.json) |
| `[[30, 12, 8]]_5` | `[7, 10]` | Set A | `m=3, L=10, e=0, g=1, b=-, ng=1` | MITM | yes | [`quinary_30_12_8.json`](codes/gf25/quinary_30_12_8.json) |
| `[[30, 14, 7]]_5` | `[6, 9]` | Set B (omar7550-2026) | `m=2, L=14, e=2, g=1, b=1, ng=1` | MITM | yes | [`quinary_30_14_7.json`](codes/gf25/quinary_30_14_7.json) |
| `[[36, 14, 9]]_5` | `[8, 11]` | Set A | `m=3, L=12, e=0, g=1, b=-, ng=1` | Split MITM | no | [`quinary_36_14_9.json`](codes/gf25/quinary_36_14_9.json) |
| `[[37, 17, 8]]_5` | `[7, 10]` | Set A | `m=3, L=12, e=1, g=1, b=1, ng=1` | MITM | no | [`quinary_37_17_8.json`](codes/gf25/quinary_37_17_8.json) |
| `[[38, 28, 5]]_5` | `[4, 5]` | Set B (optimal closed; omar7550-2026) | `m=3, L=12, e=2, g=1, b=c, ng=1` | MITM | yes | [`quinary_38_28_5.json`](codes/gf25/quinary_38_28_5.json) |
| `[[39, 29, 5]]_5` | `[4, 5]` | Set B (optimal closed; omar7550-2026) | `m=3, L=13, e=0, g=1, b=-, ng=1` | MITM | yes | [`quinary_39_29_5.json`](codes/gf25/quinary_39_29_5.json) |
| `[[43, 23, 8]]_5` | `[7, 10]` | Set A | `m=3, L=14, e=1, g=1, b=4, ng=1` | MITM | no | [`quinary_43_23_8.json`](codes/gf25/quinary_43_23_8.json) |
| `[[58, 36, 8]]_5` | `[7, 11]` | Set A | `m=4, L=14, e=2, g=c, b=c, ng=1` | MITM | no | [`quinary_58_36_8.json`](codes/gf25/quinary_58_36_8.json) |
| `[[70, 50, 7]]_5` | `[6, 10]` | Set A | `m=7, L=10, e=0, g=1, b=-, ng=1` | MITM | no | [`quinary_70_50_7.json`](codes/gf25/quinary_70_50_7.json) |
| `[[72, 52, 7]]_5` | `[6, 10]` | Set A | `m=7, L=10, e=2, g=1, b=1, ng=1` | MITM | no | [`quinary_72_52_7.json`](codes/gf25/quinary_72_52_7.json) |
| `[[73, 53, 7]]_5` | `[6, 10]` | Set A | `m=6, L=12, e=1, g=1, b=1, ng=1` | MITM | no | [`quinary_73_53_7.json`](codes/gf25/quinary_73_53_7.json) |
| `[[74, 54, 7]]_5` | `[6, 10]` | Set A | `m=6, L=12, e=2, g=1, b=c, ng=1` | MITM | no | [`quinary_74_54_7.json`](codes/gf25/quinary_74_54_7.json) |
| `[[75, 51, 8]]_5` | `[7, 12]` | Set A | `m=5, L=15, e=0, g=1, b=-, ng=1` | MITM | no | [`quinary_75_51_8.json`](codes/gf25/quinary_75_51_8.json) |
| `[[80, 56, 8]]_5` | `[7, 12]` | Set A | `m=5, L=16, e=0, g=1, b=-, ng=1` | MITM | no | [`quinary_80_56_8.json`](codes/gf25/quinary_80_56_8.json) |
| `[[80, 60, 7]]_5` | `[6, 10]` | Set A | `m=8, L=10, e=0, g=1, b=-, ng=1` | MITM | no | [`quinary_80_60_7.json`](codes/gf25/quinary_80_60_7.json) |
| `[[81, 57, 8]]_5` | `[7, 12]` | Set A | `m=5, L=16, e=1, g=1, b=1, ng=1` | MITM | no | [`quinary_81_57_8.json`](codes/gf25/quinary_81_57_8.json) |
| `[[81, 61, 7]]_5` | `[6, 10]` | Set A | `m=8, L=10, e=1, g=1, b=1, ng=1` | MITM | no | [`quinary_81_61_7.json`](codes/gf25/quinary_81_61_7.json) |
| `[[82, 58, 8]]_5` | `[7, 12]` | Set A | `m=5, L=16, e=2, g=b, b=i, ng=1` | MITM | no | [`quinary_82_58_8.json`](codes/gf25/quinary_82_58_8.json) |
| `[[82, 62, 7]]_5` | `[6, 10]` | Set A | `m=2, L=41, e=0, g=1, b=-, ng=1` | MITM | no | [`quinary_82_62_7.json`](codes/gf25/quinary_82_62_7.json) |
| `[[83, 61, 7]]_5` | `[6, 11]` | Set B (Hashimoto2026) | `m=2, L=41, e=1, g=1, b=1, ng=1` | MITM | no | [`quinary_83_61_7.json`](codes/gf25/quinary_83_61_7.json) |
| `[[84, 60, 8]]_5` | `[7, 12]` | Set A | `m=7, L=12, e=0, g=c, b=-, ng=1` | MITM | no | [`quinary_84_60_8.json`](codes/gf25/quinary_84_60_8.json) |
| `[[84, 64, 7]]_5` | `[6, 10]` | Set A | `m=7, L=12, e=0, g=4, b=-, ng=1` | MITM | no | [`quinary_84_64_7.json`](codes/gf25/quinary_84_64_7.json) |
| `[[85, 61, 8]]_5` | `[7, 12]` | Set A | `m=7, L=12, e=1, g=1, b=1, ng=1` | MITM | no | [`quinary_85_61_8.json`](codes/gf25/quinary_85_61_8.json) |
| `[[86, 66, 7]]_5` | `[6, 10]` | Set A | `m=7, L=12, e=2, g=1, b=1, ng=1` | MITM | no | [`quinary_86_66_7.json`](codes/gf25/quinary_86_66_7.json) |
| `[[96, 74, 7]]_5` | `[6, 11]` | Set A | `m=8, L=12, e=0, g=1, b=-, ng=1` | MITM | no | [`quinary_96_74_7.json`](codes/gf25/quinary_96_74_7.json) |
| `[[97, 75, 7]]_5` | `[6, 11]` | Set A | `m=8, L=12, e=1, g=1, b=1, ng=1` | MITM | no | [`quinary_97_75_7.json`](codes/gf25/quinary_97_75_7.json) |
| `[[98, 76, 7]]_5` | `[6, 11]` | Set A | `m=8, L=12, e=2, g=1, b=1, ng=1` | MITM | no | [`quinary_98_76_7.json`](codes/gf25/quinary_98_76_7.json) |

### Septenary `q = 7` over `GF(49)` (9 pure codes: 6 Set A, 3 Set B)

| Code | Live `codetables.de` | 2026 status | Structure (`m, L, e, gamma, beta, ngen`) | Prover | Zero-sym CPU | File |
| --- | --- | --- | --- | --- | --- | --- |
| `[[13, 3, 6]]_7` | `[5, 6]` | Set B (optimal closed; omar7550-2026) | `m=2, L=6, e=1, g=1, b=1, ng=1` | MITM | yes | [`septenary_13_3_6.json`](codes/gf49/septenary_13_3_6.json) |
| `[[20, 2, 9]]_7` | `[8, 10]` | Set A | `m=2, L=10, e=0, g=i, b=-, ng=1` | Split MITM | no | [`septenary_20_2_9.json`](codes/gf49/septenary_20_2_9.json) |
| `[[21, 5, 8]]_7` | `[7, 9]` | Set A | `m=2, L=10, e=1, g=6, b=K, ng=1` | MITM | no | [`septenary_21_5_8.json`](codes/gf49/septenary_21_5_8.json) |
| `[[21, 7, 7]]_7` | `[6, 8]` | Set B (Hashimoto2026) | `m=3, L=7, e=0, g=1, b=-, ng=1` | MITM | no | [`septenary_21_7_7.json`](codes/gf49/septenary_21_7_7.json) |
| `[[22, 8, 7]]_7` | `[6, 8]` | Set B (Hashimoto2026) | `m=3, L=7, e=1, g=1, b=1, ng=1` | MITM | no | [`septenary_22_8_7.json`](codes/gf49/septenary_22_8_7.json) |
| `[[24, 8, 8]]_7` | `[7, 9]` | Set A | `m=2, L=12, e=0, g=a, b=-, ng=1` | MITM | no | [`septenary_24_8_8.json`](codes/gf49/septenary_24_8_8.json) |
| `[[33, 15, 8]]_7` | `[7, 10]` | Set A | `m=2, L=16, e=1, g=1, b=K, ng=1` | MITM | no | [`septenary_33_15_8.json`](codes/gf49/septenary_33_15_8.json) |
| `[[35, 17, 8]]_7` | `[7, 10]` | Set A | `m=2, L=17, e=1, g=1, b=1, ng=1` | MITM | no | [`septenary_35_17_8.json`](codes/gf49/septenary_35_17_8.json) |
| `[[38, 20, 8]]_7` | `[7, 10]` | Set A | `m=2, L=19, e=0, g=1, b=-, ng=1` | MITM | no | [`septenary_38_20_8.json`](codes/gf49/septenary_38_20_8.json) |

### Octonary `q = 8` over `GF(64)` (9 pure codes: 5 Set A, 4 Set B)

| Code | Live `codetables.de` | 2026 status | Structure (`m, L, e, gamma, beta, ngen`) | Prover | Zero-sym CPU | File |
| --- | --- | --- | --- | --- | --- | --- |
| `[[14, 2, 7]]_8` | `[6, 7]` | Set A (optimal closed) | `m=2, L=7, e=0, g=1, b=-, ng=1` | Split MITM | yes | [`octonary_14_2_7.json`](codes/gf64/octonary_14_2_7.json) |
| `[[19, 3, 8]]_8` | `[7, 9]` | Set B (Hashimoto2026) | `m=2, L=9, e=1, g=1, b=1, ng=1` | Split MITM | no | [`octonary_19_3_8.json`](codes/gf64/octonary_19_3_8.json) |
| `[[20, 4, 8]]_8` | `[7, 9]` | Set A | `m=2, L=10, e=0, g=1, b=-, ng=1` | Split MITM | no | [`octonary_20_4_8.json`](codes/gf64/octonary_20_4_8.json) |
| `[[24, 8, 8]]_8` | `[7, 9]` | Set A | `m=3, L=8, e=0, g=1, b=-, ng=1` | Split MITM | no | [`octonary_24_8_8.json`](codes/gf64/octonary_24_8_8.json) |
| `[[25, 9, 8]]_8` | `[7, 9]` | Set A | `m=3, L=8, e=1, g=1, b=1, ng=1` | Split MITM | no | [`octonary_25_9_8.json`](codes/gf64/octonary_25_9_8.json) |
| `[[26, 10, 8]]_8` | `[7, 9]` | Set A | `m=2, L=13, e=0, g=1, b=-, ng=1` | Split MITM | no | [`octonary_26_10_8.json`](codes/gf64/octonary_26_10_8.json) |
| `[[79, 61, 7]]_8` | `[6, 9]` | Set B (Hashimoto2026) | `m=2, L=39, e=1, g=E, b=p, ng=1` | Split MITM | no | [`octonary_79_61_7.json`](codes/gf64/octonary_79_61_7.json) |
| `[[80, 62, 7]]_8` | `[6, 9]` | Set B (Hashimoto2026) | `m=8, L=10, e=0, g=1, b=-, ng=1` | Split MITM | no | [`octonary_80_62_7.json`](codes/gf64/octonary_80_62_7.json) |
| `[[91, 73, 7]]_8` | `[6, 9]` | Set B (Hashimoto2026) | `m=7, L=13, e=0, g=1, b=-, ng=1` | Split MITM | no | [`octonary_91_73_7.json`](codes/gf64/octonary_91_73_7.json) |
