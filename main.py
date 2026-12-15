"""Exact divisor sums sigma(X) for up to 128 integers below 2^62.

Small prime factors are screened out with one gcd against the product
of the primes below 1000.  What remains is decided by a deterministic
Miller-Rabin test (exact below 2^64) and split, when composite, with
Pollard's rho in Brent's form.  sigma is then the product over the
prime powers p^e of (p^(e+1) - 1) / (p - 1), in exact integers.
"""

import os
from math import gcd, isqrt


def _primes_below(limit):
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i in range(limit) if sieve[i]]


_SMALL = _primes_below(1000)
_PRIMORIAL = 1
for _p in _SMALL:
    _PRIMORIAL *= _p


def _is_prime(n):
    """Deterministic Miller-Rabin, exact for n < 2^64."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    if n < 2152302898747:
        bases = (2, 3, 5, 7, 11)
    elif n < 3825123056546413051:
        bases = (2, 3, 5, 7, 11, 13, 17, 19, 23)
    else:
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard_brent(n):
    """A nontrivial factor of composite n; deterministic restarts."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


def _factor_into(n, counts):
    """Add the prime factorisation of n > 1 into the counts dict."""
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if _is_prime(m):
            counts[m] = counts.get(m, 0) + 1
            continue
        root = isqrt(m)
        if root * root == m:
            stack.append(root)
            stack.append(root)
            continue
        d = _pollard_brent(m)
        stack.append(d)
        stack.append(m // d)


def sigma(x):
    """Sum of all positive divisors of x, 1 and x included."""
    counts = {}
    rest = x
    g = gcd(_PRIMORIAL, rest)
    if g > 1:
        for p in _SMALL:
            if g % p == 0:
                e = 0
                while rest % p == 0:
                    rest //= p
                    e += 1
                counts[p] = e
                if rest == 1:
                    break
    if rest > 1:
        _factor_into(rest, counts)
    total = 1
    for p, e in counts.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().split()
    numbers = [int(tok) for tok in data[1 : 1 + int(data[0])]]
    cache = {}
    lines = []
    for x in numbers:
        if x not in cache:
            cache[x] = str(sigma(x))
        lines.append(cache[x])
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
