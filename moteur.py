from indexation.preprocesseur import preprocess
from modeles import MODELES

class Moteur:
    def __init__(self, indexeur):
        self.index = indexeur
        self.modele_courant = "Booléen étendu"

    def set_modele(self, nom):
        if nom in MODELES:
            self.modele_courant = nom
            return True
        return False

    def rechercher(self, requete, top_n=50):
        termes = preprocess(requete)
        if not termes:
            # Try raw words if preprocessing filters everything
            termes = [w.lower() for w in requete.split() if len(w) >= 2]
        if not termes:
            return []

        modele = MODELES[self.modele_courant]
        resultats = []

        for doc in self.index.docs:
            poids = [self.index.get_poids(t, doc) for t in termes]
            score = modele.scorer(poids)
            if score > 0:
                extrait = self.index.get_extrait(doc, termes)
                resultats.append({
                    'doc': doc,
                    'score': score,
                    'type': self.index.doc_types.get(doc, '?'),
                    'extrait': extrait,
                })

        resultats.sort(key=lambda x: -x['score'])
        return resultats[:top_n]

    def liste_modeles(self):
        return list(MODELES.keys())
