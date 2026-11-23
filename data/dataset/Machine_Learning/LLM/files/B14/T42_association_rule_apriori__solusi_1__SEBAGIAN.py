import random

from itertools import combinations

rng = random.Random(512)

products = ["roti", "susu", "telur", "kopi", "gula", "keju"]

baskets = []

for _ in range(30):
    basket = set()
    has_bread = rng.random() < 0.62
    if has_bread:
        basket.add("roti")
        if rng.random() < 0.76:
            basket.add("susu")
    if rng.random() < 0.38:
        basket.add("telur")
    if rng.random() < 0.31:
        basket.add("kopi")
    if rng.random() < 0.27:
        basket.add("gula")
    if "susu" in basket and rng.random() < 0.24:
        basket.add("keju")
    baskets.append(basket)

def apriori(data, minimum):
    total = len(data)
    singletons = {frozenset([name]) for basket in data for name in basket}
    level = {itemset: sum(itemset.issubset(b) for b in data) / total for itemset in singletons}
    level = {itemset: value for itemset, value in level.items() if value >= minimum}
    frequent = dict(level)
    size = 2
    while level:
        previous = list(level)
        candidates = set()
        for left, right in combinations(previous, 2):
            merged = left | right
            if len(merged) == size and all(frozenset(part) in level for part in combinations(merged, size - 1)):
                candidates.add(merged)
        next_level = {}
        for candidate in candidates:
            support = sum(candidate.issubset(basket) for basket in data) / total
            if support >= minimum:
                next_level[candidate] = support
        frequent.update(next_level)
        level = next_level
        size += 1
    return frequent

def make_rules(patterns):
    rules = []
    for group, support in patterns.items():
        if len(group) < 2:
            continue
        for width in range(1, len(group)):
            for left_tuple in combinations(group, width):
                left = frozenset(left_tuple)
                right = group - left
                confidence = support / patterns[left]
                lift = confidence / patterns[right]
                rules.append((left, right, support, confidence, lift))
    return sorted(rules, key=lambda row: row[4], reverse=True)

minimum_support = 0.20

for name in current:
    support_map[name] = float(frame[next(iter(name))].mean())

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

rules.sort(key=lambda entry: entry["lift"], reverse=True)

print("=== POLA PEMBELIAN DENGAN DATAFRAME ===")

print("Ringkasan matriks transaksi:", frame.shape)

print("Jumlah item sering:", sum(len(key) == 1 for key in support_map))

print("Minimum support:", minimum)

print("Aturan yang terbentuk:", len(rules))

for record in rules[:6]:
    print(record["from"], "->", record["to"],
          "support", round(record["support"], 3),
          "confidence", round(record["confidence"], 3),
          "lift", round(record["lift"], 3))

print("Contoh transaksi pertama:", frame.columns[frame.iloc[0].to_numpy()].tolist())

