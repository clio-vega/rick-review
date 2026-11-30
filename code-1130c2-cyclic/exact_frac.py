"""Exact rational checks (Fractions) for Lyra 969 §3(a),(b). Brute force over all 2^{2k} outcomes."""
import itertools, random
from fractions import Fraction as F

def E_prod(pi, pj, lam, delta, linear=False):
    k = len(pi); tot = F(0)
    for w in itertools.product([0, 1], repeat=2 * k):
        wi, wj = w[:k], w[k:]
        pr = F(1)
        for s in range(k):
            pr *= pi[s] if wi[s] else 1 - pi[s]
            pr *= pj[s] if wj[s] else 1 - pj[s]
        X = [wi[s] * (wj[s] - wj[(s + 1) % k]) - delta for s in range(k)]
        if linear:
            val = 1 + lam * sum(X)
        else:
            val = F(1)
            for x in X: val *= 1 + lam * x
        tot += pr * val
    return tot

def bound_b(pi, pj, lam, delta, eps):          # her step-4 bound, as a float
    import math
    c = 1 - lam * delta; eta = lam * eps / c
    return (float(c) * math.exp(2 * eps * eta + eta ** 2 / 2)) ** len(pi)

random.seed(1130)
eps_list = [F(1, 20), F(1, 10), F(1, 4)]
fails = {"b5": 0, "b2": 0, "bound": 0, "a": 0, "lesion_a": 0}
n = 0
for k in range(2, 6):
    for eps in eps_list:
        for trial in range(25 if k < 5 else 8):
            pbi = F(random.randint(int(eps * 100) + 1, 99 - int(eps * 100)), 100)
            pbj = F(random.randint(int(eps * 100) + 1, 99 - int(eps * 100)), 100)
            pi = [pbi + eps * random.choice([-1, 1]) for _ in range(k)]
            pj = [pbj + eps * random.choice([-1, 1]) for _ in range(k)]
            f = F(random.randint(1, 1000), 1000)
            for tag, d in (("b5", 5 * eps * eps), ("b2", 2 * eps * eps)):
                lam = f / (1 + d)
                Ev = E_prod(pi, pj, lam, d)
                if Ev > 1: fails[tag] += 1
                if tag == "b5" and float(Ev) > bound_b(pi, pj, float(lam), float(d), float(eps)) + 1e-12: fails["bound"] += 1
            # (a) linear block factor, delta_a = 4 eps^2 floor(k/2)/k, cap 1/(floor(k/2)+k delta_a)
            da = 4 * eps * eps * (k // 2) / k
            lam = f / ((k // 2) + k * da)
            if E_prod(pi, pj, lam, da, linear=True) > 1: fails["a"] += 1
            n += 1
print("configs", n, "failures", fails)

# (a) exact max of E sum(U-V) over the box vs 4 eps^2 floor(k/2); min sum(U-V) = -floor(k/2)
for k in range(2, 9):
    eps = F(1, 10); pb = F(1, 2)
    best = max(sum((pb + eps * a[s]) * ((pb + eps * b[s]) - (pb + eps * b[(s + 1) % k])) for s in range(k))
               for a in itertools.product([-1, 1], repeat=k) for b in itertools.product([-1, 1], repeat=k))
    mn = min(sum(w[s] * (w[k + s] - w[k + (s + 1) % k]) for s in range(k)) for w in itertools.product([0, 1], repeat=2 * k))
    print(f"k={k}: max E sum(U-V) = {best} vs 4eps^2 floor(k/2) = {4*eps*eps*(k//2)}; min sum(U-V) = {mn} vs -{k//2}")

# step-5 arithmetic at the edge eps^2 = 1/5, lam = 1/(1+delta)
eps2 = F(1, 5); d = 5 * eps2; lam = 1 / (1 + d); c = 1 - lam * d
print("step5 edge: rhs/delta =", eps2 * (2 / c + lam / (2 * c * c)) / d)
