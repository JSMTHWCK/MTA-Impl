from figures import fig3
from max_reach import max_reach
import time

m = fig3()
#tests resolution
for N in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512):
    start = time.time()
    print(f"T=2  N={N:3d}  h={1/N:.4f}  Pmax = {max_reach(m, 2, N):.6f}")
    print(f"elapsed : {time.time() - start}")
    print()

#tests time
for T in (1, 2, 4, 8, 16, 25):
    start = time.time()
    print(f"T={T}, N=16, h={1/16:.4f}  Pmax = {max_reach(m, T, 16):.6f}")
    print(f"elapsed : {time.time() - start}")
    print()

#hybrid of the two
