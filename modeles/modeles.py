import math

# ─────────────────────────────────────────────
# Booléen classique
# ─────────────────────────────────────────────
class BooleanClassique:
    def scorer(self, poids):
        return 1.0 if all(w > 0 for w in poids) else 0.0

# ─────────────────────────────────────────────
# Booléen étendu (p-norm, p=2)
# ─────────────────────────────────────────────
class BooleanEtendu:
    def __init__(self, p=2):
        self.p = p

    def ou(self, poids):
        if not poids: return 0
        return (sum(w ** self.p for w in poids) / len(poids)) ** (1 / self.p)

    def et(self, poids):
        if not poids: return 0
        return 1 - (sum((1 - w) ** self.p for w in poids) / len(poids)) ** (1 / self.p)

    def scorer(self, poids):
        return (self.ou(poids) + self.et(poids)) / 2

# ─────────────────────────────────────────────
# Flou Lukasiewicz
# ─────────────────────────────────────────────
class FlouLukasiewicz:
    def et_liste(self, poids):
        if not poids: return 0
        r = 1
        for w in poids: r *= w
        return r

    def ou_liste(self, poids):
        if not poids: return 0
        r = 0
        for w in poids: r = r + w - r * w
        return r

    def scorer(self, poids):
        return (self.et_liste(poids) + self.ou_liste(poids)) / 2

# ─────────────────────────────────────────────
# Flou Kraft (min-max)
# ─────────────────────────────────────────────
class FlouKraft:
    def scorer(self, poids):
        if not poids: return 0
        return (min(poids) + max(poids)) / 2

# ─────────────────────────────────────────────
# Vectoriel - Cosinus
# ─────────────────────────────────────────────
class Cosinus:
    def scorer(self, poids):
        if not poids: return 0
        norm = math.sqrt(sum(w * w for w in poids))
        return norm / math.sqrt(len(poids)) if norm > 0 else 0

# ─────────────────────────────────────────────
# Vectoriel - Dice
# ─────────────────────────────────────────────
class Dice:
    def scorer(self, poids):
        n = len(poids)
        if n == 0: return 0
        non_zero = sum(1 for w in poids if w > 0)
        total = sum(poids)
        denom = non_zero + n
        return (2 * total) / denom if denom > 0 else 0

# ─────────────────────────────────────────────
# Vectoriel - Jaccard
# ─────────────────────────────────────────────
class Jaccard:
    def scorer(self, poids):
        if not poids: return 0
        s = sum(poids)
        sq = sum(w * w for w in poids)
        denom = sq + len(poids) - s
        return s / denom if denom > 0 else 0

# ─────────────────────────────────────────────
# Vectoriel - Overlap
# ─────────────────────────────────────────────
class Overlap:
    def scorer(self, poids):
        if not poids: return 0
        non_zero = sum(1 for w in poids if w > 0)
        return non_zero / len(poids)

# ─────────────────────────────────────────────
# Vectoriel - Euclidienne (distance → similarité)
# ─────────────────────────────────────────────
class Euclidienne:
    def scorer(self, poids):
        if not poids: return 0
        dist = math.sqrt(sum((1 - w) ** 2 for w in poids))
        return 1 / (1 + dist)

# ─────────────────────────────────────────────
# Vectoriel - Produit scalaire
# ─────────────────────────────────────────────
class ProduitScalaire:
    def scorer(self, poids):
        if not poids: return 0
        return sum(poids) / len(poids)


MODELES = {
    "Booléen classique": BooleanClassique(),
    "Booléen étendu":    BooleanEtendu(),
    "Lukasiewicz":       FlouLukasiewicz(),
    "Kraft":             FlouKraft(),
    "Cosinus":           Cosinus(),
    "Dice":              Dice(),
    "Jaccard":           Jaccard(),
    "Overlap":           Overlap(),
    "Euclidienne":       Euclidienne(),
    "Produit scalaire":  ProduitScalaire(),
}
