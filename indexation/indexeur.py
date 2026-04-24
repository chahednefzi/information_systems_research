import os
import math
from indexation.extracteur import extract_text, get_doc_type
from indexation.preprocesseur import preprocess

class Indexeur:
    def __init__(self):
        self.docs = {}        # filename -> list of tokens
        self.raw_text = {}    # filename -> raw text (for excerpts)
        self.doc_types = {}   # filename -> type (PDF, TXT, etc.)
        self.tf = {}          # filename -> {term: tf}
        self.idf = {}         # term -> idf
        self.tfidf = {}       # filename -> {term: tfidf}

    def construire(self, dossier):
        print(f"[INDEX] Scanning: {dossier}")
        extensions = ('.pdf', '.txt', '.html', '.htm', '.docx')
        fichiers = []
        for f in os.listdir(dossier):
            if f.lower().endswith(extensions):
                fichiers.append(os.path.join(dossier, f))

        print(f"[INDEX] Found {len(fichiers)} documents")

        for filepath in fichiers:
            fname = os.path.basename(filepath)
            raw = extract_text(filepath)
            if not raw.strip():
                continue
            tokens = preprocess(raw)
            if not tokens:
                continue
            self.docs[fname] = tokens
            self.raw_text[fname] = raw
            self.doc_types[fname] = get_doc_type(filepath)
            self.tf[fname] = self._compute_tf(tokens)

        # IDF
        N = len(self.docs)
        all_terms = set(t for tokens in self.docs.values() for t in tokens)
        for term in all_terms:
            df = sum(1 for tokens in self.docs.values() if term in tokens)
            self.idf[term] = math.log((N + 1) / (df + 1)) + 1

        # TF-IDF
        for fname in self.docs:
            self.tfidf[fname] = {
                term: self.tf[fname].get(term, 0) * self.idf.get(term, 0)
                for term in self.tf[fname]
            }

        print(f"[INDEX] Indexed {len(self.docs)} documents")

    def _compute_tf(self, tokens):
        tf = {}
        total = len(tokens)
        for t in tokens:
            tf[t] = tf.get(t, 0) + 1
        for t in tf:
            tf[t] = tf[t] / total
        return tf

    def get_poids(self, terme, doc):
        return self.tfidf.get(doc, {}).get(terme, 0)

    def get_extrait(self, doc, termes, nb_chars=200):
        """Return excerpt containing query terms with positions"""
        text = self.raw_text.get(doc, "")
        if not text:
            return ""
        text_lower = text.lower()
        best_pos = -1
        for terme in termes:
            pos = text_lower.find(terme)
            if pos != -1:
                best_pos = pos
                break
        if best_pos == -1:
            return text[:nb_chars].strip() + "..."
        start = max(0, best_pos - 50)
        end = min(len(text), start + nb_chars)
        extrait = text[start:end].strip()
        if start > 0:
            extrait = "..." + extrait
        if end < len(text):
            extrait = extrait + "..."
        return extrait
