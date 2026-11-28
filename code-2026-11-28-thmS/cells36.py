"""Independent recount of Lemma 36 (2026-11-27c2-Q597-MC.tex), not importing the engine.
Cell (e,0)x(0,f), e,f puzzle unit vectors in Z[w6] (6 each).  phi = z0*e + z1*f, z0,z1 = e^{-/+ s i pi/12}.
psi(e,0)=e, psi(0,f)=f.  F = psi o phi^{-1}: orientation sign = sign det(psi cols) * sign det(phi cols).
Also checks the Z[w6] -> Z[w3] identification: phi_engine = z0*(x0 + zeta^s x1), zeta = e^{i pi/6}."""
import cmath, math
W6 = cmath.exp(1j*math.pi/3); units = [W6**k for k in range(6)]
cross = lambda a, b: (a.conjugate()*b).imag
for s in (+1, -1):
    z0, z1 = cmath.exp(-s*1j*math.pi/12), cmath.exp(s*1j*math.pi/12)
    tally = {}
    for e in units:
        for f in units:
            dpsi = cross(e, f); dphi = cross(z0*e, z1*f)
            ang = math.degrees(math.acos(max(-1, min(1, ((z0*e).conjugate()*(z1*f)).real))))
            kind = 'square' if abs(ang-90) < 1e-9 else 'rhombus'
            orient = 'degenerate' if abs(dpsi) < 1e-12 else ('preserved' if dpsi*dphi > 0 else 'REVERSED')
            tally[(kind, orient)] = tally.get((kind, orient), 0) + 1
    print(f"sign {s:+d}:", tally, " z1/z0 = e^{%+.0f deg i}" % math.degrees(cmath.phase(z1/z0)))
# identification: x = a + b*w6 = (a+b) + b*w3 since w6 = 1 + w3
W3 = cmath.exp(2j*math.pi/3); print("w6 - (1+w3) =", abs(W6-(1+W3)))
