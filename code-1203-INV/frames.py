"""Re-derive Step 0 from the engine's own frames (not from PROVE's table). For each send, enumerate the four
orientations of source and target nests, find target orientations within 60 deg of the source orientation, and
report the Note's inverse direction."""
import sys, cmath, math
sys.path.insert(0, '/home/clio/projects/proofs/code-1130-Q585-K1')
from common import census, mosaic_of
from flock import unit_dir
lam, mu, nt, T0, cc = next(iter(census(3, 1)))
b = mosaic_of(T0, nt)
ang = lambda z: round(math.degrees(cmath.phase(z)) % 360, 6)
F = {n: (unit_dir(b.nest[i]['u']), unit_dir(b.nest[i]['w'])) for i, n in enumerate('ABC')}
for n in 'ABC': print(n, 'u,w =', ang(F[n][0]), ang(F[n][1]))
def orients(n):
    u, w = F[n]; return [(u, w), (w, u), (-u, -w), (-w, -u)]
def close(a, b): return abs(a-b) < 1e-9
def note(src, tgt, d):
    for E, N in orients(src):
        dirs = {'E': E, 'N': N, 'S': -N, 'W': -E}
        name = [k for k, v in dirs.items() if close(v, d)]
        if not name: continue
        for E2, N2 in orients(tgt):
            r = E2/E
            if close(N2/N, r) and abs(cmath.phase(r)) <= math.pi/3 + 1e-9:
                inv = {'E': 'S', 'S': 'E', 'N': 'W', 'W': 'N'}[name[0]] if not close(r, 1) else {'E':'W','W':'E','N':'S','S':'N'}[name[0]]
                dv = {'E': E2, 'N': N2, 'S': -N2, 'W': -E2}[inv]
                print(f'{src}->{tgt} d={ang(d)}: (E,N)=({ang(E)},{ang(N)}) {name[0]}; (E\',N\')=({ang(E2)},{ang(N2)}) rot {ang(r)}; inverse {inv} = {ang(dv)}')
note('A', 'B', F['A'][1]); note('A', 'C', F['A'][0]); note('C', 'A', F['C'][1])
print('u_B =', ang(F['B'][0]), ' w_C =', ang(F['C'][1]), ' u_A =', ang(F['A'][0]))
