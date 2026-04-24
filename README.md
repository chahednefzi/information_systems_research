# 🔍 Mini Search Engine — Information Retrieval System

> A modular Information Retrieval System built in Python, supporting multi-format document indexing across **10 retrieval models** — from Boolean logic to vector space similarity.

---

## ✨ Features

- 📄 **Multi-format indexing** — PDF, TXT, HTML, DOCX
- ⚖️ **TF-IDF weighting** with an inverted index
- 🔎 **10 retrieval models** across 3 families
- 📊 **Ranked results** in descending relevance order
- 🖍️ **Query term highlighting** in results
- 🗂️ **Filter by document type**
- 📂 **Direct document opening** from the GUI
- 🖥️ **Graphical interface** built with Tkinter

---

## 🧠 Retrieval Models

### Boolean
| Model | Description |
|-------|-------------|
| Classic Boolean | AND / OR / NOT operators on an inverted index |
| Extended Boolean | Partial matching with soft Boolean operators |

### Fuzzy Logic
| Model | Description |
|-------|-------------|
| Łukasiewicz | Fuzzy complement, union and intersection |
| Kraft | Weighted fuzzy retrieval with threshold control |

### Vector Space
| Model | Description |
|-------|-------------|
| Cosine Similarity | Angle between document and query vectors |
| Dice Coefficient | 2 · \|A∩B\| / (\|A\| + \|B\|) |
| Jaccard | \|A∩B\| / \|A∪B\| |
| Overlap | \|A∩B\| / min(\|A\|, \|B\|) |
| Euclidean Distance | L2 norm between TF-IDF vectors |
| Dot Product | Raw inner product of term weight vectors |

---

## 🏗️ Architecture

The system follows a **3-layer architecture**:

```
┌─────────────────────────────────────┐
│          Interface Layer            │  ← Tkinter GUI
│   search bar · filters · results    │
├─────────────────────────────────────┤
│            Model Layer              │  ← Scoring functions
│   Boolean · Fuzzy · Vector Space    │
├─────────────────────────────────────┤
│           Indexing Layer            │  ← Text pipeline
│  extract → tokenize → TF-IDF index  │
└─────────────────────────────────────┘
```

---

## 📁 Project Structure

```
project/
│
├── indexation/          # Text extraction, preprocessing, indexing
│   ├── extraction.py    # PDF, TXT, HTML, DOCX parsers
│   ├── preprocessing.py # Tokenization & stopword removal
│   └── indexing.py      # TF-IDF computation & inverted index
│
├── modeles/             # Retrieval model implementations
│   ├── boolean.py       # Classic & Extended Boolean
│   ├── fuzzy.py         # Łukasiewicz & Kraft
│   └── vector.py        # Cosine, Dice, Jaccard, Overlap, Euclidean, Dot
│
├── interface/           # Tkinter GUI components
│
├── moteur.py            # Search engine core
└── main.py              # Entry point
```

---

## 🛠️ Installation

**Prerequisites:** Python 3.8+

```bash
pip install PyPDF2 python-docx nltk
```

You may also need to download NLTK data:

```python
import nltk
nltk.download('stopwords')
nltk.download('punkt')
```

---

## ▶️ Run

```bash
python main.py
```

---

## 🛠️ Technologies

- **Python 3** — core language
- **PyPDF2** — PDF text extraction
- **python-docx** — DOCX parsing
- **NLTK** — tokenization & stopwords
- **Tkinter** — graphical user interface

---

## 🚀 Roadmap

- [ ] Add **BM25** ranking model
- [ ] Improve preprocessing with **stemming & lemmatization**
- [ ] Deploy as a **Flask web application**

---

## 📄 License

MIT — feel free to use, modify, and distribute.