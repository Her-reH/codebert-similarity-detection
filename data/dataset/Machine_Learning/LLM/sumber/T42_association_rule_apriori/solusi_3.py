import random
from itertools import combinations

class AprioriMiner:
    def __init__(self, min_support=0.22):
        self.min_support = min_support
        self.supports = {}

    def support_of(self, itemset, records):
        return sum(itemset <= row for row in records) / len(records)

    def fit(self, records):
        universe = set().union(*records)
        level = {frozenset([item]) for item in universe}
        level = {entry for entry in level if self.support_of(entry, records) >= self.min_support}
        self.supports = {entry: self.support_of(entry, records) for entry in level}
        size = 2
        while level:
            candidates = set()
            for a, b in combinations(level, 2):
                union = a | b
                if len(union) != size:
                    continue
                if all(frozenset(part) in level for part in combinations(union, size - 1)):
                    candidates.add(union)
            survivors = set()
            for candidate in candidates:
                rate = self.support_of(candidate, records)
                if rate >= self.min_support:
                    survivors.add(candidate)
                    self.supports[candidate] = rate
            level = survivors
            size += 1
        return self

    def rules(self):
        output = []
        for union, support in self.supports.items():
            if len(union) <= 1:
                continue
            for part_size in range(1, len(union)):
                for piece in combinations(union, part_size):
                    left = frozenset(piece)
                    right = union - left
                    conf = support / self.supports[left]
                    lift = conf / self.supports[right]
                    output.append((left, right, support, conf, lift))
        return sorted(output, key=lambda value: value[-1], reverse=True)


randomizer = random.Random(901)
menu = ["mie", "sosis", "telur", "sambal", "air", "roti"]
transactions = []
for idx in range(36):
    cart = set()
    noodle = randomizer.random() < 0.57
    if noodle:
        cart.add("mie")
        if randomizer.random() < 0.73:
            cart.add("sambal")
    for product, chance in [("sosis", 0.35), ("telur", 0.40), ("air", 0.29), ("roti", 0.31)]:
        if randomizer.random() < chance:
            cart.add(product)
    transactions.append(cart)

engine = AprioriMiner(0.22).fit(transactions)
results = engine.rules()
print("=== MINING ASOSIASI PRODUK ===")
print("Transaksi diproses:", len(transactions))
print("Item yang dipertimbangkan:", menu)
print("Banyak frequent itemset:", len(engine.supports))
print("Jumlah aturan:", len(results))
for a, b, support, confidence, lift in results[:5]:
    print("Jika", sorted(a), "maka", sorted(b),
          "| S:", round(support, 3), "C:", round(confidence, 3), "L:", round(lift, 3))
