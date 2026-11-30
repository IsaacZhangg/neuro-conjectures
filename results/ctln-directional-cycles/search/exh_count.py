import pickle, numpy as np, itertools
from dc import digraphs
from exh_pairs import subsets
table = pickle.load(open("pairs3.pkl", "rb"))
blocks = [(adj, F, B) for m in (1, 2, 3) for adj in digraphs(m) for F in subsets(m) for B in subsets(m)]
idx = {}
for i, (adj, F, B) in enumerate(blocks): idx.setdefault((adj, B), []).append(i)
n = len(blocks)
D = np.zeros((n, n), dtype=np.float64)
for i, (adj, F, B) in enumerate(blocks):
    for r in table.get((adj, F), []):
        D[i, idx[r]] = 1
print("blocks", n, "pairs", D.sum())
D2 = D @ D
print("N=3 labeled cycles", np.trace(D2 @ D), "N=4", np.sum(D2 * D2.T))
np.save("D.npy", D.astype(np.int8)); pickle.dump(blocks, open("blocks3.pkl", "wb"))
