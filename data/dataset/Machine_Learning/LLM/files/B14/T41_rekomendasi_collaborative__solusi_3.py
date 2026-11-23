import numpy as np

class FactorRecommender:
    def __init__(self, seed=223, factors=4, rate=0.006):
        self.rng = np.random.default_rng(seed)
        self.factors = factors
        self.rate = rate

    def fit(self, matrix, rounds=32):
        self.rows, self.cols = matrix.shape
        observed = np.argwhere(matrix > 0)
        self.mean = float(matrix[matrix > 0].mean())
        self.user_vec = self.rng.normal(0, 0.15, (self.rows, self.factors))
        self.item_vec = self.rng.normal(0, 0.15, (self.cols, self.factors))
        self.user_bias = np.zeros(self.rows)
        self.item_bias = np.zeros(self.cols)
        self.observed = observed
        for epoch in range(rounds):
            self.rng.shuffle(observed)
            for user, item in observed:
                error = matrix[user, item] - self.estimate(user, item)
                self.user_bias[user] += self.rate * (error - 0.02 * self.user_bias[user])
                self.item_bias[item] += self.rate * (error - 0.02 * self.item_bias[item])
                old_user = self.user_vec[user].copy()
                self.user_vec[user] += self.rate * (error * self.item_vec[item] - 0.02 * self.user_vec[user])
                self.item_vec[item] += self.rate * (error * old_user - 0.02 * self.item_vec[item])
        return self

    def estimate(self, user, item):
        return self.mean + self.user_bias[user] + self.item_bias[item] + self.user_vec[user] @ self.item_vec[item]

    def recommend(self, matrix, user, count=3):
        scores = np.array([self.estimate(user, j) for j in range(self.cols)])
        scores[matrix[user] > 0] = -np.inf
        return np.argsort(scores)[::-1][:count], scores

rng = np.random.default_rng(223)
truth = rng.integers(1, 6, size=(16, 10)).astype(float)
truth[rng.random(truth.shape) < 0.32] = 0
held = np.argwhere(truth > 0)[::7]
training = truth.copy()
training[held[:, 0], held[:, 1]] = 0
model = FactorRecommender().fit(training)
errors = [truth[u, i] - model.estimate(u, i) for u, i in held]
rmse = float(np.sqrt(np.mean(np.square(errors))))
items, scores = model.recommend(training, 5)
print("=== PEMFAKTORAN MATRIKS SEDERHANA ===")
print("Jumlah rating untuk pelatihan:", len(model.observed))
print("RMSE sampel evaluasi:", round(rmse, 3))
print("Saran bagi pengguna indeks 5:")
for item in items:
    print("Item", int(item), "prediksi", round(float(scores[item]), 2))
print("Rata-rata rating yang diamati:", round(model.mean, 3))
print("Jumlah faktor laten:", model.factors)
print("Rating pengguna target sebelum rekomendasi:", truth[5].tolist())
print("Item yang belum pernah diberi rating:", int(np.count_nonzero(training[5] == 0)))
for user_id in range(3):
    predicted_profile = [round(model.estimate(user_id, item_id), 2) for item_id in range(model.cols)]
    print("Prediksi profil pengguna", user_id, ":", predicted_profile)
assert model.user_vec.shape == (16, 4)
assert model.item_vec.shape == (10, 4)
