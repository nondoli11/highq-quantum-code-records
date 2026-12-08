#!/usr/bin/env python3
"""
Standalone zero-dependency verifier for high-q (q in {5, 7, 8}) quantum
stabilizer code certificates over GF(25), GF(49), and GF(64).

Uses Python 3 standard library only. For every JSON certificate, checks:
  1. Exact field metadata (q, field, primitive_poly, hermitian_conjugation,
     alphabet), exact matrix dimensions (n - k) / 2 rows x n columns, entry
     bounds strictly inside the field alphabet, and canonical RREF form of G.
  2. Exact Hermitian self-orthogonality G * G^H == 0 over GF(q^2) (with
     Frobenius conjugation x^H = x^q) and exact rank_{GF(q^2)}(G) == (n - k) / 2.
  3. Explicit GF(q)-symplectic equivalence: expanding each row g of G into
     {g, a*g} over the GF(q)-basis {1, a} of GF(q^2)/GF(q) yields an
     (n - k) x 2n matrix [H_X | H_Z] over GF(q) satisfying
     H_X H_Z^T - H_Z H_X^T == 0 over GF(q) and rank_{GF(q)}([H_X | H_Z]) == n - k.
  4. Exact shift automorphism T(C) == C matching (m, L, e, gamma, beta),
     including unitarity gamma * gamma^q == 1, beta == null for e == 0,
     beta^L == gamma for e == 1, and even L with beta^(L/2) == gamma for e == 2.
  5. Exact generator consistency: rebuilding the GF(q^2) code rowspace from
     generators yields the exact same canonical RREF matrix as G.
  6. Explicit tight weight-d logical witness v in GF(q^2)^n: exact Hamming
     weight d, Hermitian orthogonal to every row of G (and GF(q)-symplectic
     orthogonal to every row of [H_X | H_Z]), and strictly outside
     rowspace_{GF(q^2)}(G).

Usage:
  python3 verify.py codes/
  python3 verify.py codes/gf25/ codes/gf49/ codes/gf64/
  python3 verify.py codes/gf64/octonary_14_2_7.json
  python3 verify.py --selftest [codes/]
"""
import copy
import glob
import json
import os
import re
import sys


class PrimeQuadraticField:
    """GF(p^2) = GF(p)[a] / (a^2 - a - c0) with element x = x0 + p*x1."""

    def __init__(self, p, c0, alphabet, field_name, prim_poly):
        self.q = p
        self.q2 = p * p
        self.field_name = field_name
        self.primitive_poly = prim_poly
        self.hermitian_conjugation = f"x^{p}"
        self.alphabet = alphabet
        self.s2i = {ch: i for i, ch in enumerate(alphabet)}
        self.unitary_order = p + 1

        q2 = self.q2
        add = [[0] * q2 for _ in range(q2)]
        sub = [[0] * q2 for _ in range(q2)]
        mul = [[0] * q2 for _ in range(q2)]
        for x in range(q2):
            x0, x1 = x % p, x // p
            for y in range(q2):
                y0, y1 = y % p, y // p
                add[x][y] = ((x0 + y0) % p) + p * ((x1 + y1) % p)
                sub[x][y] = ((x0 - y0) % p) + p * ((x1 - y1) % p)
                r0 = (x0 * y0 + c0 * x1 * y1) % p
                r1 = (x0 * y1 + x1 * y0 + x1 * y1) % p
                mul[x][y] = r0 + p * r1
        inv = [0] * q2
        for x in range(1, q2):
            for y in range(1, q2):
                if mul[x][y] == 1:
                    inv[x] = y
                    break
        conj = [0] * q2
        for x in range(q2):
            r = 1
            for _ in range(p):
                r = mul[r][x]
            conj[x] = r

        self.add = add
        self.sub = sub
        self.mul = mul
        self.inv = inv
        self.conj = conj
        self.basis_a = p
        self.unitary_set = {x for x in range(1, q2) if mul[x][conj[x]] == 1}
        self.unitary_syms = {alphabet[x]: x for x in self.unitary_set}

        # Explicit GF(p) subfield arithmetic tables
        self.sub_add = [[(x + y) % p for y in range(p)] for x in range(p)]
        self.sub_sub = [[(x - y) % p for y in range(p)] for x in range(p)]
        self.sub_mul = [[(x * y) % p for y in range(p)] for x in range(p)]
        self.sub_inv = [0] * p
        for x in range(1, p):
            for y in range(1, p):
                if (x * y) % p == 1:
                    self.sub_inv[x] = y
                    break

    def decomp(self, u):
        return (u % self.q, u // self.q)


class GF64Field:
    """GF(64) = GF(2)[a] / (a^6 + a^4 + a^3 + a + 1), polynomial 0x5b."""

    def __init__(self):
        self.q = 8
        self.q2 = 64
        self.field_name = "GF(64)"
        self.primitive_poly = "a^6 + a^4 + a^3 + a + 1 over GF(2)"
        self.hermitian_conjugation = "x^8"
        self.alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
        self.s2i = {ch: i for i, ch in enumerate(self.alphabet)}
        self.unitary_order = 9

        add = [[x ^ y for y in range(64)] for x in range(64)]
        sub = add
        mul = [[0] * 64 for _ in range(64)]
        for x in range(64):
            for y in range(64):
                a, b, r = x, y, 0
                for _ in range(6):
                    if b & 1:
                        r ^= a
                    hi = a & 32
                    a = (a << 1) & 63
                    if hi:
                        a ^= 0x1B
                    b >>= 1
                mul[x][y] = r
        inv = [0] * 64
        for x in range(1, 64):
            for y in range(1, 64):
                if mul[x][y] == 1:
                    inv[x] = y
                    break
        conj = [0] * 64
        for x in range(64):
            r = 1
            for _ in range(8):
                r = mul[r][x]
            conj[x] = r

        self.add = add
        self.sub = sub
        self.mul = mul
        self.inv = inv
        self.conj = conj
        self.basis_a = 2
        self.unitary_set = {x for x in range(1, 64) if mul[x][conj[x]] == 1}
        self.unitary_syms = {self.alphabet[x]: x for x in self.unitary_set}

        # Explicit GF(8) subfield {x in GF(64) : x^8 == x}, indexed 0..7
        f8_elems = sorted(x for x in range(64) if conj[x] == x)
        if len(f8_elems) != 8 or f8_elems[0] != 0 or f8_elems[1] != 1:
            raise RuntimeError("GF(8) subfield construction failed")
        f8_idx = {val: idx for idx, val in enumerate(f8_elems)}
        self.f8_elems = f8_elems
        self.sub_add = [[f8_idx[f8_elems[i] ^ f8_elems[j]] for j in range(8)] for i in range(8)]
        self.sub_sub = self.sub_add
        self.sub_mul = [[f8_idx[mul[f8_elems[i]][f8_elems[j]]] for j in range(8)] for i in range(8)]
        self.sub_inv = [0] * 8
        for i in range(1, 8):
            self.sub_inv[i] = f8_idx[inv[f8_elems[i]]]

        decomp_map = {}
        for ix, x in enumerate(f8_elems):
            for iz, z in enumerate(f8_elems):
                u = x ^ mul[z][2]
                decomp_map[u] = (ix, iz)
        if len(decomp_map) != 64:
            raise RuntimeError("GF(8)-basis decomposition of GF(64) failed")
        self._decomp = decomp_map

    def decomp(self, u):
        return self._decomp[u]


FIELDS = {
    5: PrimeQuadraticField(
        p=5,
        c0=3,
        alphabet="0123456789abcdefghijklmno",
        field_name="GF(25)",
        prim_poly="a^2 + 4a + 2 over GF(5)",
    ),
    7: PrimeQuadraticField(
        p=7,
        c0=4,
        alphabet="0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLM",
        field_name="GF(49)",
        prim_poly="a^2 + 6a + 3 over GF(7)",
    ),
    8: GF64Field(),
}


def field_pow(fld, base, exp):
    out = 1
    mul = fld.mul
    for _ in range(exp):
        out = mul[out][base]
    return out


def parse_row(fld, row_str, n, label):
    if not isinstance(row_str, str) or len(row_str) != n:
        raise ValueError(f"{label} must be a string of length {n}")
    s2i = fld.s2i
    out = []
    for ch in row_str:
        val = s2i.get(ch)
        if val is None:
            raise ValueError(f"{label} contains invalid {fld.field_name} entry {ch!r}")
        out.append(val)
    return out


def herm_ip(fld, u, v):
    acc = 0
    add = fld.add
    mul = fld.mul
    conj = fld.conj
    for a, b in zip(u, v):
        if a and b:
            acc = add[acc][mul[a][conj[b]]]
    return acc


def symp_inner(fld, ax, az, bx, bz):
    acc = 0
    s_add = fld.sub_add
    s_sub = fld.sub_sub
    s_mul = fld.sub_mul
    for j in range(len(ax)):
        term = s_sub[s_mul[ax[j]][bz[j]]][s_mul[az[j]][bx[j]]]
        acc = s_add[acc][term]
    return acc


def rref_matrix(rows, sub_tbl, mul_tbl, inv_tbl):
    if not rows:
        return [], []
    mat = [row[:] for row in rows]
    nrows = len(mat)
    ncols = len(mat[0])
    r = 0
    pivs = []
    for c in range(ncols):
        if r >= nrows:
            break
        piv = -1
        for i in range(r, nrows):
            if mat[i][c]:
                piv = i
                break
        if piv == -1:
            continue
        if piv != r:
            mat[r], mat[piv] = mat[piv], mat[r]
        inv = inv_tbl[mat[r][c]]
        if inv != 1:
            mat[r] = [mul_tbl[v][inv] for v in mat[r]]
        piv_row = mat[r]
        for i in range(nrows):
            if i != r and mat[i][c]:
                fac = mat[i][c]
                row_i = mat[i]
                for j in range(c, ncols):
                    if piv_row[j]:
                        row_i[j] = sub_tbl[row_i[j]][mul_tbl[fac][piv_row[j]]]
        pivs.append(c)
        r += 1
    return mat[:r], pivs


def in_span(fld, vec, rref_rows, pivs):
    w = vec[:]
    ncols = len(w)
    sub = fld.sub
    mul = fld.mul
    for idx, p in enumerate(pivs):
        fac = w[p]
        if fac:
            prow = rref_rows[idx]
            for j in range(p, ncols):
                if prow[j]:
                    w[j] = sub[w[j]][mul[fac][prow[j]]]
    return all(v == 0 for v in w)


def shift_block(fld, vec, L, steps, gam_val):
    steps %= L
    out = [0] * L
    mul = fld.mul
    for j in range(L):
        nj = j + steps
        if nj < L:
            out[nj] = vec[j]
        else:
            out[nj - L] = mul[vec[j]][gam_val]
    return out


def apply_shift_T(fld, vec, L, m, e, gam_val, beta_val):
    out = []
    for b in range(m):
        out.extend(shift_block(fld, vec[b * L:(b + 1) * L], L, 1, gam_val))
    if e == 1:
        out.append(fld.mul[vec[m * L]][beta_val])
    elif e == 2:
        out.append(fld.mul[vec[m * L + 1]][beta_val])
        out.append(vec[m * L])
    return out


def rebuild_from_generators(fld, n, L, m, e, gam_val, beta_val, generators):
    rows = []
    uord = fld.unitary_order
    for gi, gen in enumerate(generators):
        if not isinstance(gen, list) or len(gen) != m:
            raise ValueError(f"generator {gi} must have {m} blocks")
        blocks = [parse_row(fld, gen[b], L, f"generators[{gi}][{b}]") for b in range(m)]
        for sh in range(L):
            row = []
            for b in range(m):
                row.extend(shift_block(fld, blocks[b], L, sh, gam_val))
            if gi == 0:
                if e == 1:
                    row.append(field_pow(fld, beta_val, sh % uord))
                elif e == 2:
                    val = field_pow(fld, beta_val, (sh >> 1) % uord)
                    row.append(val if (sh & 1) == 0 else 0)
                    row.append(val if (sh & 1) == 1 else 0)
            else:
                row.extend([0] * e)
            if len(row) != n:
                raise ValueError(f"rebuilt row length {len(row)} != {n}")
            rows.append(row)
    return rref_matrix(rows, fld.sub, fld.mul, fld.inv)


def expand_symplectic(fld, g_rows):
    hx = []
    hz = []
    mul = fld.mul
    decomp = fld.decomp
    for row in g_rows:
        for mult in (1, fld.basis_a):
            rx = []
            rz = []
            for c in row:
                xq, zq = decomp(mul[c][mult])
                rx.append(xq)
                rz.append(zq)
            hx.append(rx)
            hz.append(rz)
    return hx, hz


def verify_obj(obj):
    if not isinstance(obj, dict):
        raise ValueError("certificate must be a JSON object")
    q = int(obj["q"])
    if q not in FIELDS:
        raise ValueError(f"unsupported alphabet size q={q}; expected one of {sorted(FIELDS)}")
    fld = FIELDS[q]

    if obj.get("field") != fld.field_name:
        raise ValueError(f"field mismatch: got {obj.get('field')!r}, expected {fld.field_name!r}")
    if obj.get("primitive_poly") != fld.primitive_poly:
        raise ValueError(f"primitive_poly mismatch: got {obj.get('primitive_poly')!r}, expected {fld.primitive_poly!r}")
    if obj.get("hermitian_conjugation") != fld.hermitian_conjugation:
        raise ValueError(f"hermitian_conjugation mismatch: got {obj.get('hermitian_conjugation')!r}, expected {fld.hermitian_conjugation!r}")
    if obj.get("alphabet") != fld.alphabet:
        raise ValueError("alphabet mismatch for " + fld.field_name)
    if obj.get("pure") is not True:
        raise ValueError("certificate must have pure=true")

    n = int(obj["n"])
    k = int(obj["k"])
    d = int(obj["d"])
    r = n - k
    if r <= 0 or k < 0 or d < 1 or (r % 2) != 0:
        raise ValueError(f"invalid parameters [[{n},{k},{d}]]_{q}")
    rq2 = r // 2

    # 1. Exact GF(q^2) matrix dimensions (n - k) / 2 x n, entry bounds, and canonical RREF
    g_raw = obj["G"]
    if not isinstance(g_raw, list) or len(g_raw) != rq2:
        raise ValueError(f"expected {rq2} {fld.field_name} rows in G")
    g_rows = [parse_row(fld, g_raw[i], n, f"G[{i}]") for i in range(rq2)]

    # 2. Exact Hermitian self-orthogonality G * G^H == 0 and rank_{GF(q^2)}(G) == (n - k) / 2
    for u in range(rq2):
        for v in range(u, rq2):
            if herm_ip(fld, g_rows[u], g_rows[v]) != 0:
                raise ValueError(f"rows {u} and {v} are not Hermitian orthogonal over {fld.field_name}")

    g_rref, g_pivs = rref_matrix(g_rows, fld.sub, fld.mul, fld.inv)
    if len(g_pivs) != rq2:
        raise ValueError(f"{fld.field_name} rank is {len(g_pivs)}, expected {rq2}")
    if g_rref != g_rows:
        raise ValueError(f"G is not in canonical RREF over {fld.field_name}")

    # 3. Explicit GF(q)-symplectic [H_X | H_Z] check
    hx, hz = expand_symplectic(fld, g_rows)
    for u in range(r):
        for v in range(u, r):
            if symp_inner(fld, hx[u], hz[u], hx[v], hz[v]) != 0:
                raise ValueError(f"GF({q})-symplectic rows {u} and {v} do not commute")
    _, fq_pivs = rref_matrix(
        [hx[i] + hz[i] for i in range(r)],
        fld.sub_sub,
        fld.sub_mul,
        fld.sub_inv,
    )
    if len(fq_pivs) != r:
        raise ValueError(f"GF({q}) rank of [H_X | H_Z] is {len(fq_pivs)}, expected {r}")

    # 4. Exact shift automorphism T(C) == C
    m = int(obj["m"])
    L = int(obj["L"])
    e = int(obj["e"])
    gamma_str = obj["gamma"]
    beta_str = obj.get("beta")
    ngen = int(obj["ngen"])
    gens = obj["generators"]

    if m <= 0 or L <= 0 or m * L + e != n:
        raise ValueError(f"m*L + e = {m}*{L} + {e} != {n}")
    if e not in (0, 1, 2):
        raise ValueError(f"unsupported border e={e}")
    if gamma_str not in fld.unitary_syms:
        raise ValueError(f"non-unitary or invalid shift gamma={gamma_str!r} for {fld.field_name}")
    gam_val = fld.unitary_syms[gamma_str]

    beta_val = None
    if e == 0:
        if beta_str is not None:
            raise ValueError(f"e=0 requires beta=null, got {beta_str!r}")
    elif e == 1:
        if beta_str not in fld.unitary_syms:
            raise ValueError(f"e=1 requires unitary beta for {fld.field_name}, got {beta_str!r}")
        beta_val = fld.unitary_syms[beta_str]
        if field_pow(fld, beta_val, L % fld.unitary_order) != gam_val:
            raise ValueError(f"border eigenvalue condition beta^L == gamma failed ({beta_str}^{L} != {gamma_str})")
    elif e == 2:
        if (L % 2) != 0:
            raise ValueError("e=2 requires even block length L")
        if beta_str not in fld.unitary_syms:
            raise ValueError(f"e=2 requires unitary beta for {fld.field_name}, got {beta_str!r}")
        beta_val = fld.unitary_syms[beta_str]
        if field_pow(fld, beta_val, (L // 2) % fld.unitary_order) != gam_val:
            raise ValueError(f"border eigenvalue condition beta^(L/2) == gamma failed ({beta_str}^{L // 2} != {gamma_str})")

    if ngen not in (1, 2) or not isinstance(gens, list) or len(gens) != ngen:
        raise ValueError(f"len(generators) != ngen={ngen}")

    for i in range(rq2):
        t_row = apply_shift_T(fld, g_rows[i], L, m, e, gam_val, beta_val)
        if not in_span(fld, t_row, g_rref, g_pivs):
            raise ValueError(f"row {i} fails shift automorphism T(C) == C")

    # 5. Exact generator rebuild matches G
    gen_rref, gen_pivs = rebuild_from_generators(fld, n, L, m, e, gam_val, beta_val, gens)
    if len(gen_pivs) != rq2 or gen_pivs != g_pivs or gen_rref != g_rref:
        raise ValueError(f"rebuilt generator rowspace does not match G (rank {len(gen_pivs)} vs {rq2})")

    # 6. Explicit tight weight-d logical witness v in C^{perp_H} \ C
    wv = parse_row(fld, obj["witness"], n, "witness")
    wwt = int(obj["witness_weight"])
    actual_wt = sum(1 for v in wv if v != 0)
    if actual_wt != d or wwt != d:
        raise ValueError(f"witness weight {actual_wt} (field {wwt}) != d={d}")
    for u in range(rq2):
        if herm_ip(fld, g_rows[u], wv) != 0:
            raise ValueError(f"witness is not Hermitian orthogonal to row {u}")
    wx = [fld.decomp(v)[0] for v in wv]
    wz = [fld.decomp(v)[1] for v in wv]
    for u in range(r):
        if symp_inner(fld, wx, wz, hx[u], hz[u]) != 0:
            raise ValueError(f"witness fails GF({q})-symplectic orthogonality with row {u}")
    if in_span(fld, wv, g_rref, g_pivs):
        raise ValueError("witness lies inside code C (not a logical operator)")

    return q, n, k, d, rq2


def verify_code(path):
    with open(path, "r", encoding="utf-8") as fh:
        obj = json.load(fh)
    return verify_obj(obj)


def _expect_fail(tag, obj, substr):
    try:
        verify_obj(obj)
    except ValueError as exc:
        msg = str(exc)
        if substr not in msg:
            raise AssertionError(f"selftest {tag}: expected {substr!r} in {msg!r}")
        print(f"[SELFTEST PASS] {tag:34s} -> rejected ({msg})")
        return
    raise AssertionError(f"selftest {tag}: tampered input unexpectedly passed!")


def run_field_selftest(sample_path):
    with open(sample_path, "r", encoding="utf-8") as fh:
        base = json.load(fh)
    q = int(base["q"])
    fld = FIELDS[q]
    n = int(base["n"])
    prefix = f"q={q}"

    # 0. Positive baseline
    verify_obj(base)
    print(f"[SELFTEST PASS] {prefix + ':baseline_valid':34s} -> accepted ({os.path.basename(sample_path)})")

    # 1. Wrong field metadata (primitive_poly)
    t0 = copy.deepcopy(base)
    t0["primitive_poly"] = "a^2 + 1"
    _expect_fail(f"{prefix}:wrong_primitive_poly", t0, "primitive_poly mismatch")

    # 2. Corrupted entry outside field alphabet
    t1 = copy.deepcopy(base)
    t1["G"][0] = "?" + t1["G"][0][1:]
    _expect_fail(f"{prefix}:corrupted_entry", t1, f"invalid {fld.field_name} entry")

    # 3. Non-Hermitian row in G
    found_nh = False
    for pos in range(n):
        cand = copy.deepcopy(base)
        ch = cand["G"][0][pos]
        nch = "1" if ch == "0" else "0"
        cand["G"][0] = cand["G"][0][:pos] + nch + cand["G"][0][pos + 1:]
        try:
            verify_obj(cand)
        except ValueError as exc:
            if "not Hermitian orthogonal" in str(exc):
                _expect_fail(f"{prefix}:non_hermitian_row", cand, "not Hermitian orthogonal")
                found_nh = True
                break
    if not found_nh:
        raise AssertionError(f"could not construct non-Hermitian mutation for q={q}")

    # 4. Deficient rank (duplicate row in G)
    t3 = copy.deepcopy(base)
    t3["G"][-1] = t3["G"][0]
    _expect_fail(f"{prefix}:wrong_rank", t3, f"{fld.field_name} rank")

    # 5. Wrong shift automorphism (change unitary gamma or beta)
    t4 = copy.deepcopy(base)
    alt_u = next(s for s in sorted(fld.unitary_syms) if s != t4["gamma"])
    if t4["e"] == 0:
        t4["gamma"] = alt_u
        _expect_fail(f"{prefix}:wrong_shift", t4, "shift automorphism")
    elif t4["e"] == 1:
        alt_b = next(s for s in sorted(fld.unitary_syms) if s != t4["beta"] and field_pow(fld, fld.unitary_syms[s], t4["L"] % fld.unitary_order) != fld.unitary_syms[t4["gamma"]])
        t4["beta"] = alt_b
        _expect_fail(f"{prefix}:wrong_shift", t4, "beta^L == gamma")
    else:
        alt_b = next(s for s in sorted(fld.unitary_syms) if s != t4["beta"] and field_pow(fld, fld.unitary_syms[s], (t4["L"] // 2) % fld.unitary_order) != fld.unitary_syms[t4["gamma"]])
        t4["beta"] = alt_b
        _expect_fail(f"{prefix}:wrong_shift", t4, "beta^(L/2) == gamma")

    # 6. Corrupted generator polynomial
    t5 = copy.deepcopy(base)
    g0 = t5["generators"][0][0]
    t5["generators"][0][0] = ("1" if g0[0] == "0" else "0") + g0[1:]
    _expect_fail(f"{prefix}:corrupted_generator", t5, "rebuilt generator rowspace")

    # 7. Witness lying strictly inside code C
    t6 = copy.deepcopy(base)
    row0 = t6["G"][0]
    wt0 = sum(1 for ch in row0 if ch != "0")
    t6["witness"] = row0
    t6["witness_weight"] = wt0
    t6["d"] = wt0
    _expect_fail(f"{prefix}:witness_inside_C", t6, "lies inside code C")

    # 8. Witness failing Hermitian orthogonality (same weight d)
    found_wno = False
    for pos in range(n):
        cur = base["witness"][pos]
        if cur != "0":
            for nxt in fld.alphabet[1:8]:
                if nxt == cur:
                    continue
                cand = copy.deepcopy(base)
                cand["witness"] = cand["witness"][:pos] + nxt + cand["witness"][pos + 1:]
                try:
                    verify_obj(cand)
                except ValueError as exc:
                    if "witness is not Hermitian orthogonal" in str(exc):
                        _expect_fail(f"{prefix}:witness_non_orthogonal", cand, "witness is not Hermitian orthogonal")
                        found_wno = True
                        break
            if found_wno:
                break
    if not found_wno:
        raise AssertionError(f"could not construct non-orthogonal witness mutation for q={q}")

    # 9. Wrong witness weight
    t8 = copy.deepcopy(base)
    t8["witness_weight"] = int(t8["d"]) - 1
    _expect_fail(f"{prefix}:wrong_witness_weight", t8, "witness weight")
    return 10


def _sort_key(path):
    bn = os.path.basename(path)
    q_ord = {"quinary": 5, "septenary": 7, "octonary": 8}
    m = re.match(r"^(quinary|septenary|octonary)_(\d+)_(\d+)_(\d+)\.json$", bn)
    if m:
        return (0, q_ord[m.group(1)], int(m.group(2)), int(m.group(3)), int(m.group(4)), path)
    return (1, 0, 0, 0, 0, path)


def collect_paths(args):
    if not args:
        args = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "codes")]
    paths = []
    for arg in args:
        if os.path.isdir(arg):
            found = glob.glob(os.path.join(arg, "**", "*.json"), recursive=True)
            paths.extend(found)
        else:
            paths.append(arg)
    return sorted(set(paths), key=_sort_key)


def main(argv):
    args = argv[1:]
    if args and args[0] == "--selftest":
        paths = collect_paths(args[1:])
        if not paths:
            print("ERROR: no code JSON files found for selftest.", file=sys.stderr)
            return 1
        by_q = {}
        for p in paths:
            with open(p, "r", encoding="utf-8") as fh:
                obj = json.load(fh)
            q = int(obj["q"])
            if q not in by_q or (obj.get("e") == 0 and by_q[q][1] != 0):
                by_q[q] = (p, obj.get("e"))
        missing = [q for q in (5, 7, 8) if q not in by_q]
        if missing:
            print(f"ERROR: selftest requires at least one certificate for each q in (5, 7, 8); missing {missing}", file=sys.stderr)
            return 1
        total_checks = 0
        for q in (5, 7, 8):
            total_checks += run_field_selftest(by_q[q][0])
        print(f"\nSELFTEST SUMMARY: {total_checks}/{total_checks} PASS (3 positive + {total_checks - 3} negative checks across GF(25), GF(49), GF(64))")
        return 0

    paths = collect_paths(args)
    if not paths:
        print("ERROR: no code JSON files found.", file=sys.stderr)
        return 1

    passed = 0
    failed = 0
    for path in paths:
        rel = os.path.relpath(path)
        try:
            q, n, k, d, rq2 = verify_code(path)
            passed += 1
            print(
                f"[PASS {passed:2d}/{len(paths)}] {rel:34s} "
                f"[[{n:2d}, {k:2d}, {d:2d}]]_{q}  r={rq2:2d}  "
                f"herm=0  F{q}symp=OK  T(C)=C  gen=OK  wit=wt-{d}"
            )
        except Exception as exc:
            failed += 1
            print(f"[FAIL] {rel}: {exc}", file=sys.stderr)

    print(f"\nSUMMARY: {passed}/{len(paths)} PASS, {failed} FAIL")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
