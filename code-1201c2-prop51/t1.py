from puzzles import enumerate_puzzles
import mosaic
from migrate import Board, journey, Stuck
from mosaic import Geo
import sys
n = int(sys.argv[1]); g = Geo(1)
P = enumerate_puzzles(n, 1, 1)
ok = st = 0; stats = {}; wrong = 0
for lab in P:
    B = Board(n, lab, g)
    A = B.nest[0]
    corners = [c for c in A if (c[0]+1, c[1]) not in A and (c[0], c[1]+1) not in A]
    for c in corners:
        for tgt, vec in ((1, B.frames[0]['w']), (2, B.frames[0]['u'])):
            B2 = Board(n, lab, g)
            try:
                s, cell = journey(B2, 0, c, vec, stats); ok += 1
                wrong += (s != tgt)
                B2.rebuild_edges(); B2.check_tiling()
            except Stuck as e:
                st += 1; print('stuck', e)
print('journeys ok', ok, 'stuck', st, 'wrong nest', wrong, stats)
