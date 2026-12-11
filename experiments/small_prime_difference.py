import pandas as pd
from itertools import product
from sympy import divisors, nextprime, randprime


def hit(x, L, U):
    return any(
        L <= d <= U
        for d in divisors(abs(x), generator=True)
    )

def close_primes(bits, diff_bits):
    lo, hi = 1 << (bits - 1), 1 << bits
    target = 1 << (diff_bits - 1)
    while True:
        p = randprime(lo, hi)
        gap = int(2 * (target * p) ** 0.5)
        q = nextprime(p + gap)
        if q < hi:
            return p, q

def sample(bits, diff_bits):
    p, q = close_primes(bits, diff_bits)
    Lambda = (p - q) ** 2 / (4 * (p * q) ** 0.5)
    return q - p, Lambda

def experiment(samples, eps):
    hits = 0
    for gap, Lambda in samples:
        L = int(Lambda ** (1 / 3))
        U = int(Lambda ** (1 / 3 + eps))
        hits += hit(gap, L, U)
    return hits / len(samples)

def experiments(T=100):
    rows = []
    bits_values = [100, 120, 140, 160]
    diff_values = [20, 40, 60]
    eps_values = [0.01, 0.02, 0.03, 0.04]
    for bits, diff_bits in product(bits_values, diff_values):
        print(
            f"Generating: bits={bits}, "
            f"lambda_bits={diff_bits}"
        )
        samples = [
            sample(bits, diff_bits)
            for _ in range(T)
        ]
        for eps in eps_values:
            qp = experiment(samples, eps)

            print(f"  eps={eps}: {qp}")
            rows.append((2 * bits, diff_bits, eps, qp))
    table = pd.DataFrame(
        rows,
        columns=["bits", "lambda_bits", "eps", "perc"],
    )
    table.to_csv(
        "results/small_prime_difference.csv",
        sep=",",
        index=False,
    )
    return table


tables = experiments(T=100)
