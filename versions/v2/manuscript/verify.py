"""Exact coefficient and denominator checks for Theorem 1."""
from fractions import Fraction
from itertools import product
from math import factorial, lcm

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23)
TERMS = {
    2: (1, 1, 2, 18, 862, 185582, 165592644, 599576207236, 8764375895813558,
        516573425446007525398, 122710727732550268600238492, 117431929105754130321446873061820),
    3: (1, 2, 6, 122, 32242, 85808250, 2130201408474, 487143290951349930,
        1021074261736069185881850, 19547957495950654924427730234138,
        3408841202663503254998708590894515413082),
}


def check(u, v, c, shift):
    bad = [p for p in PRIMES if (u-v) % p == 0 and c % p]
    weights = [0]
    f = [Fraction(1)]
    observed = predicted = 1
    for n in range(1, 25):
        s = sum(u**(n-1-j) * v**j for j in range(n))
        weights.append(c * s**(n-shift))
        f.append(sum(weights[i] * f[n-i] for i in range(1, n+1)) / n)
        observed = lcm(observed, f[n].denominator)
        for p in bad:
            m = n
            while m % p == 0:
                predicted *= p
                m //= p
            if n % p == 0 and (factorial(n)*f[n]) % p != pow(c, n//p, p):
                raise ArithmeticError((u, v, c, shift, n, p))
        if observed != predicted:
            raise ArithmeticError((u, v, c, shift, n, observed, predicted))
    if v == shift == 1 and u in TERMS and c == u-1:
        if tuple(f[:len(TERMS[u])]) != TERMS[u]:
            raise ArithmeticError(('OEIS', u))


for triple in product(range(-3, 4), repeat=3):
    for shift in (0, 1):
        check(*triple, shift)
check(4, 1, 1, 0)
print("All common denominators and prime-cycle residues agree through degree 24.")
print("686 grid series and the fractional variant of A155210.")
print("OEIS A181316 degrees 0-10 and A180606 degrees 0-11 agree.")
