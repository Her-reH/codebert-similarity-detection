import pandas as pd
from itertools import combinations
import numpy as np

seed = 824
labels = ["beras", "ayam", "cabai", "minyak", "teh", "biskuit", "kopi"]
random_state = np.random.default_rng(seed)
rows = []
for cart_id in range(34):
    selected = np.array([0.58, 0.44, 0.30, 0.51, 0.36, 0.33, 0.28]) > random_state.random(len(labels))
    if selected[0] and 0.70 > random_state.random():
        selected[3] = True
    if selected[4] and 0.42 > random_state.random():
        selected[5] = True
    rows.append(selected)

frame = pd.DataFrame(rows, columns=labels, index=[f"TR{n:03d}" for n in range(len(rows))])
support_map = {}
minimum = 0.18
current = {frozenset([column]) for column in frame.columns
           if minimum <= float(frame[column].mean())}
for name in current:
    support_map[name] = float(frame[next(iter(name))].mean())

width = 2
while current:
    candidates = set()
    for first, second in combinations(current, 2):
        joined = first | second
        if width == len(joined) and all(frozenset(part) in current
                                        for part in combinations(joined, width - 1)):
            candidates.add(joined)
    next_level = set()
    for candidate in candidates:
        columns = list(candidate)
        value = float(frame[columns].all(axis=1).mean())
        if minimum <= value:
            support_map[candidate] = value
            next_level.add(candidate)
    current = next_level
    width += 1

rules = []
for itemset, sup in support_map.items():
    if 1 == len(itemset):
        continue
    for split in range(1, len(itemset)):
        for antecedent_tuple in combinations(itemset, split):
            antecedent = frozenset(antecedent_tuple)
            consequent = itemset - antecedent
            confidence = sup / support_map[antecedent]
            improvement = confidence / support_map[consequent]
            rules.append({"from": ",".join(sorted(antecedent)),
                          "to": ",".join(sorted(consequent)),
                          "support": sup, "confidence": confidence, "lift": improvement})
print("=== POLA PEMBELIAN DENGAN DATAFRAME ===")

rules.sort(key=lambda entry: entry["lift"], reverse=True)
print("Ringkasan matriks transaksi:", frame.shape)
print("Jumlah item sering:", sum(1 == len(key) for key in support_map))
print("Minimum support:", minimum)
print("Aturan yang terbentuk:", len(rules))
for record in rules[:6]:
    print(record["from"], "->", record["to"],
          "support", round(record["support"], 3),
          "confidence", round(record["confidence"], 3),
          "lift", round(record["lift"], 3))
print("Contoh transaksi pertama:", frame.columns[frame.iloc[0].to_numpy()].tolist())
