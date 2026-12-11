import pandas as pd
from math import gcd, ceil
from sympy import factorint, randprime


def hit(x, L, U):
    return any(L <= r <= U for r in factorint(abs(x)))

def find_ab(p, q, max_s=None):
    L = ceil((2 * q) ** (1 / 3))
    U = int(2 * q ** (1 / 3))
    pairs_checked = 0
    s = 2
    while max_s is None or s <= max_s:
        for a in range(1, s):
            b = s - a
            if gcd(a, b) != 1:
                continue
            pairs_checked += 1
            x = abs(a * p - b * q)
            if x > 1 and any(
                L <= r <= U
                for r in factorint(x)
            ):
                return s, a, b, pairs_checked
        s += 1
    return None, None, None, None, pairs_checked

def experiment(bits, T=100, max_B=None):
    lo, hi = 1 << (bits - 1), 1 << bits
    rows = []
    for sample in range(1, T + 1):
        p, q = sorted((
            randprime(lo, hi),
            randprime(lo, hi),
        ))
        B, a, b, pairs_checked = find_ab(p, q, max_B)
        rows.append({
            "sample": sample,
            "bits_n": (p * q).bit_length(),
            "bound_a_b": B,
            "a": a,
            "b": b,
            "required_pairs_ab": pairs_checked,
        })
        print(
            f"bits={bits}, sample={sample}/{T}, "
            f"s={B}, a={a}, b={b}"
        )
    return pd.DataFrame(rows)

def experiments(
    T=100,
    bit_values=(20, 40, 80, 100, 120),
    max_B=None,
):
    details = []
    summary = []
    for bits in bit_values:
        print(f"\nProcessing {bits}-bit primes")
        table = experiment(
            bits=bits,
            T=T,
            max_B=max_B,
        )
        table.insert(0, "prime_bits", bits)
        details.append(table)
        successful = table.dropna(subset=["bound_a_b"])
        summary.append({
            "bits_n": 2 * bits,
            "absolute_sample_bound_a_b": (
                int(successful["bound_a_b"].max())
                if len(successful) == T
                else None
            ),
            "average_sample_bound_a_b": (
                successful["bound_a_b"].mean()
                if len(successful) > 0
                else None
            ),
            "average_required_pairs_ab": (
                successful["required_pairs_ab"].mean()
                if len(successful) > 0
                else None
            ),
            "expected_required_pairs_ab": int(bits / 2),
        })
    details = pd.concat(details, ignore_index=True)
    summary = pd.DataFrame(summary)
    details.to_csv(
        "results/minimal_ab_details.csv",
        sep=",",
        index=False,
    )
    summary.to_csv(
        "results/minimal_ab_summary.csv",
        sep=",",
        index=False,
    )
    return details, summary


details, summary = experiments(T=100)