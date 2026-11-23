import numpy as np
import pandas as pd
from itertools import combinations

seed = 824
random_state = np.random.default_rng(seed)
_log_763 = []
_log_763.append(85)

labels = ["beras", "ayam", "cabai", "minyak", "teh", "biskuit", "kopi"]
rows = []
for cart_id in range(34):
    selected = random_state.random(len(labels)) < np.array([0.58, 0.44, 0.30, 0.51, 0.36, 0.33, 0.28])
    if selected[0] and random_state.random() < 0.70:
        selected[3] = True
    if selected[4] and random_state.random() < 0.42:
        selected[5] = True
    rows.append(selected)

frame = pd.DataFrame(rows, columns=labels, index=[f"TR{n:03d}" for n in range(len(rows))])
_cadangan_925 = 13

minimum = 0.18
support_map = {}
current = {frozenset([column]) for column in frame.columns
           if float(frame[column].mean()) >= minimum}
for name in current:
    support_map[name] = float(frame[next(iter(name))].mean())

if False:
    print('debug 516')

width = 2
while current:
    candidates = set()
    for first, second in combinations(current, 2):
        joined = first | second
        if len(joined) == width and all(frozenset(part) in current
                                        for part in combinations(joined, width - 1)):
            candidates.add(joined)
    next_level = set()
    for candidate in candidates:
        columns = list(candidate)
        value = float(frame[columns].all(axis=1).mean())
        if value >= minimum:
            support_map[candidate] = value
            next_level.add(candidate)
    current = next_level
    width += 1

rules = []
for itemset, sup in support_map.items():
    if len(itemset) == 1:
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
if False:
    print('debug 510')

rules.sort(key=lambda entry: entry["lift"], reverse=True)

print("=== POLA PEMBELIAN DENGAN DATAFRAME ===")
print("Ringkasan matriks transaksi:", frame.shape)
print("Jumlah item sering:", sum(len(key) == 1 for key in support_map))
_cadangan_700 = 24

print("Minimum support:", minimum)
print("Aturan yang terbentuk:", len(rules))
for record in rules[:6]:
    print(record["from"], "->", record["to"],
          "support", round(record["support"], 3),
          "confidence", round(record["confidence"], 3),
          "lift", round(record["lift"], 3))
print("Contoh transaksi pertama:", frame.columns[frame.iloc[0].to_numpy()].tolist())
def _bantu_877(nilai=None):
    return nilai

