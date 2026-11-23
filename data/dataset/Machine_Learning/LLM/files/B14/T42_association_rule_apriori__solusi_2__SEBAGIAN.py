import numpy as np

import pandas as pd

from itertools import combinations

seed = 824

random_state = np.random.default_rng(seed)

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

minimum = 0.18

support_map = {}

current = {frozenset([column]) for column in frame.columns
           if float(frame[column].mean()) >= minimum}

frequent_sets = apriori(baskets, minimum_support)

association_rules = make_rules(frequent_sets)

print("=== APRIORI UNTUK KERANJANG BELANJA ===")

print("Jumlah transaksi:", len(baskets))

print("Ambang support:", minimum_support)

print("Itemset yang lolos:", len(frequent_sets))

for group, value in sorted(frequent_sets.items(), key=lambda row: (len(row[0]), sorted(row[0]))):
    print("Frequent", sorted(group), "support", round(value, 3))

print("Lima aturan dengan lift tertinggi:")

for left, right, sup, conf, lift in association_rules[:5]:
    print(sorted(left), "=>", sorted(right), "support", round(sup, 3),
          "confidence", round(conf, 3), "lift", round(lift, 3))

