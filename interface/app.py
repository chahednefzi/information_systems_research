import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import os
import subprocess
import sys
import threading
import time

# Color theme
BG_DARK    = "#0f1117"
BG_CARD    = "#1a1d27"
BG_INPUT   = "#22263a"
ACCENT     = "#4f8ef7"
ACCENT2    = "#7c5cbf"
TEXT_MAIN  = "#e8eaf6"
TEXT_DIM   = "#7986cb"
TEXT_SCORE = "#64ffda"
HIGHLIGHT  = "#ffeb3b"
HL_BG      = "#2a2500"
SUCCESS    = "#69f0ae"
ERR        = "#ef5350"
TYPE_COLORS = {
    "PDF":  "#ef5350",
    "TXT":  "#66bb6a",
    "HTML": "#29b6f6",
    "DOCX": "#ab47bc",
}

class Interface:
    def __init__(self, moteur):
        self.moteur = moteur
        self.resultats = []
        self.last_termes = []

        self.root = tk.Tk()
        self.root.title("SRI — Système de Recherche d'Information")
        self.root.geometry("1100x750")
        self.root.configure(bg=BG_DARK)
        self.root.minsize(800, 600)

        self._build_ui()
        self.root.mainloop()

    def _build_ui(self):
        # ── Header ────────────────────────────────────────────────
        header = tk.Frame(self.root, bg=BG_DARK)
        header.pack(fill=tk.X, padx=20, pady=(18, 0))

        tk.Label(header, text="SRI", font=("Georgia", 32, "bold"),
                 fg=ACCENT, bg=BG_DARK).pack(side=tk.LEFT)
        tk.Label(header, text="  Recherche d'Information",
                 font=("Georgia", 18), fg=TEXT_DIM, bg=BG_DARK).pack(side=tk.LEFT, pady=6)

        # Stats label top-right
        self.lbl_stats = tk.Label(header, text="", font=("Courier", 10),
                                  fg=TEXT_DIM, bg=BG_DARK)
        self.lbl_stats.pack(side=tk.RIGHT, padx=10)

        # Separator
        tk.Frame(self.root, height=2, bg=ACCENT2).pack(fill=tk.X, padx=20, pady=8)

        # ── Search bar ────────────────────────────────────────────
        search_frame = tk.Frame(self.root, bg=BG_DARK)
        search_frame.pack(fill=tk.X, padx=20, pady=4)

        self.entry = tk.Entry(search_frame, font=("Consolas", 14),
                              bg=BG_INPUT, fg=TEXT_MAIN, insertbackground=ACCENT,
                              relief=tk.FLAT, bd=8)
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=6)
        self.entry.bind("<Return>", lambda e: self._search())
        self.entry.focus()

        btn_search = tk.Button(search_frame, text="🔍 Chercher",
                               font=("Consolas", 12, "bold"),
                               bg=ACCENT, fg="white", relief=tk.FLAT,
                               padx=18, pady=6, cursor="hand2",
                               command=self._search)
        btn_search.pack(side=tk.LEFT, padx=(8, 0))

        # ── Model selector ────────────────────────────────────────
        model_frame = tk.Frame(self.root, bg=BG_DARK)
        model_frame.pack(fill=tk.X, padx=20, pady=6)

        tk.Label(model_frame, text="MODÈLE :", font=("Consolas", 10),
                 fg=TEXT_DIM, bg=BG_DARK).pack(side=tk.LEFT)

        self.modele_var = tk.StringVar(value="Booléen étendu")
        modeles = self.moteur.liste_modeles()

        for nom in modeles:
            rb = tk.Radiobutton(
                model_frame, text=nom, variable=self.modele_var, value=nom,
                font=("Consolas", 9), fg=TEXT_MAIN, bg=BG_DARK,
                selectcolor=BG_CARD, activebackground=BG_DARK,
                activeforeground=ACCENT, command=self._on_model_change
            )
            rb.pack(side=tk.LEFT, padx=6)

        # ── Filter bar ────────────────────────────────────────────
        filter_frame = tk.Frame(self.root, bg=BG_DARK)
        filter_frame.pack(fill=tk.X, padx=20, pady=2)

        tk.Label(filter_frame, text="FILTRE TYPE :", font=("Consolas", 10),
                 fg=TEXT_DIM, bg=BG_DARK).pack(side=tk.LEFT)

        self.filter_var = tk.StringVar(value="Tous")
        for ftype in ["Tous", "PDF", "TXT", "HTML", "DOCX"]:
            color = TYPE_COLORS.get(ftype, TEXT_DIM)
            rb = tk.Radiobutton(
                filter_frame, text=ftype, variable=self.filter_var, value=ftype,
                font=("Consolas", 9), fg=color, bg=BG_DARK,
                selectcolor=BG_CARD, activebackground=BG_DARK,
                activeforeground=color, command=self._apply_filter
            )
            rb.pack(side=tk.LEFT, padx=6)

        # ── Status bar ────────────────────────────────────────────
        self.lbl_status = tk.Label(self.root, text="Prêt — saisissez une requête",
                                   font=("Consolas", 10), fg=TEXT_DIM, bg=BG_DARK,
                                   anchor=tk.W)
        self.lbl_status.pack(fill=tk.X, padx=20, pady=2)

        # ── Results area ──────────────────────────────────────────
        self.results_frame_outer = tk.Frame(self.root, bg=BG_DARK)
        self.results_frame_outer.pack(fill=tk.BOTH, expand=True, padx=20, pady=(4, 12))

        canvas = tk.Canvas(self.results_frame_outer, bg=BG_DARK,
                           highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.results_frame_outer, orient=tk.VERTICAL,
                                  command=canvas.yview)
        self.results_inner = tk.Frame(canvas, bg=BG_DARK)

        self.results_inner.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=self.results_inner, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Mouse wheel
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(
            -1 if e.delta > 0 else 1, "units"))
        self.canvas = canvas

    def _on_model_change(self):
        self.moteur.set_modele(self.modele_var.get())
        if self.entry.get().strip():
            self._search()

    def _search(self):
        requete = self.entry.get().strip()
        if not requete:
            return
        self.lbl_status.config(text="Recherche en cours...", fg=ACCENT)
        self.root.update()

        t0 = time.time()
        self.moteur.set_modele(self.modele_var.get())
        self.resultats = self.moteur.rechercher(requete)
        elapsed = time.time() - t0

        from indexation.preprocesseur import preprocess
        self.last_termes = preprocess(requete)
        if not self.last_termes:
            self.last_termes = [w.lower() for w in requete.split()]

        self._apply_filter()

        n = len(self.resultats)
        self.lbl_status.config(
            text=f"{n} résultat(s) ({elapsed:.2f}s) — Modèle : {self.modele_var.get()}",
            fg=SUCCESS if n > 0 else ERR
        )
        self.lbl_stats.config(
            text=f"📄 {len(self.moteur.index.docs)} docs indexés"
        )

    def _apply_filter(self):
        ftype = self.filter_var.get()
        filtered = self.resultats
        if ftype != "Tous":
            filtered = [r for r in self.resultats if r['type'] == ftype]
        self._render_results(filtered)

    def _render_results(self, resultats):
        for widget in self.results_inner.winfo_children():
            widget.destroy()

        if not resultats:
            tk.Label(self.results_inner, text="Aucun résultat trouvé.",
                     font=("Georgia", 14), fg=TEXT_DIM, bg=BG_DARK
                     ).pack(pady=40)
            return

        for i, res in enumerate(resultats, 1):
            self._build_card(i, res)

    def _build_card(self, rank, res):
        card = tk.Frame(self.results_inner, bg=BG_CARD,
                        relief=tk.FLAT, bd=0)
        card.pack(fill=tk.X, pady=4, padx=2)

        # Left accent bar
        type_color = TYPE_COLORS.get(res['type'], TEXT_DIM)
        tk.Frame(card, width=5, bg=type_color).pack(side=tk.LEFT, fill=tk.Y)

        inner = tk.Frame(card, bg=BG_CARD, padx=12, pady=8)
        inner.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Top row: rank, filename, type badge, score
        top = tk.Frame(inner, bg=BG_CARD)
        top.pack(fill=tk.X)

        tk.Label(top, text=f"#{rank}", font=("Consolas", 11, "bold"),
                 fg=TEXT_DIM, bg=BG_CARD, width=4).pack(side=tk.LEFT)

        tk.Label(top, text=res['doc'], font=("Consolas", 12, "bold"),
                 fg=TEXT_MAIN, bg=BG_CARD).pack(side=tk.LEFT)

        tk.Label(top, text=f" [{res['type']}]", font=("Consolas", 10),
                 fg=type_color, bg=BG_CARD).pack(side=tk.LEFT)

        score_pct = res['score'] * 100
        tk.Label(top, text=f"Score: {score_pct:.1f}%",
                 font=("Consolas", 11, "bold"),
                 fg=TEXT_SCORE, bg=BG_CARD).pack(side=tk.RIGHT)

        # Score bar
        bar_outer = tk.Frame(inner, bg=BG_INPUT, height=4)
        bar_outer.pack(fill=tk.X, pady=(2, 6))
        bar_outer.pack_propagate(False)
        bar_w = max(1, int(res['score'] * 400))
        tk.Frame(bar_outer, width=bar_w, height=4, bg=ACCENT).pack(side=tk.LEFT)

        # Excerpt with keyword highlighting
        extrait = res.get('extrait', '')
        if extrait:
            txt = tk.Text(inner, height=2, font=("Consolas", 10),
                          bg=BG_INPUT, fg=TEXT_DIM, relief=tk.FLAT,
                          wrap=tk.WORD, bd=4, state=tk.NORMAL)
            txt.pack(fill=tk.X)
            self._insert_with_highlight(txt, extrait, self.last_termes)
            txt.config(state=tk.DISABLED)

        # Open button
        btn_frame = tk.Frame(inner, bg=BG_CARD)
        btn_frame.pack(anchor=tk.E)
        doc_name = res['doc']
        tk.Button(btn_frame, text="📂 Ouvrir",
                  font=("Consolas", 9), fg=ACCENT, bg=BG_CARD,
                  relief=tk.FLAT, cursor="hand2",
                  command=lambda d=doc_name: self._open_doc(d)
                  ).pack(side=tk.RIGHT)

    def _insert_with_highlight(self, txt_widget, text, termes):
        txt_widget.tag_configure("highlight", foreground=HIGHLIGHT, background=HL_BG,
                                 font=("Consolas", 10, "bold"))
        txt_widget.tag_configure("normal", foreground=TEXT_DIM)

        text_lower = text.lower()
        pos = 0
        regions = []

        for terme in termes:
            start = 0
            while True:
                idx = text_lower.find(terme, start)
                if idx == -1:
                    break
                regions.append((idx, idx + len(terme)))
                start = idx + 1

        if not regions:
            txt_widget.insert(tk.END, text, "normal")
            return

        regions.sort()
        # Merge overlapping
        merged = []
        for s, e in regions:
            if merged and s <= merged[-1][1]:
                merged[-1] = (merged[-1][0], max(merged[-1][1], e))
            else:
                merged.append([s, e])

        cur = 0
        for s, e in merged:
            if cur < s:
                txt_widget.insert(tk.END, text[cur:s], "normal")
            txt_widget.insert(tk.END, text[s:e], "highlight")
            cur = e
        if cur < len(text):
            txt_widget.insert(tk.END, text[cur:], "normal")

    def _open_doc(self, doc_name):
        # Search in all possible locations
        possible_dirs = [
            "collections",
            "TP2-Indexation-main/pdfs-main",
            "pdfs-main",
            ".",
        ]
        for d in possible_dirs:
            path = os.path.join(d, doc_name)
            if os.path.exists(path):
                try:
                    if sys.platform == "win32":
                        os.startfile(path)
                    elif sys.platform == "darwin":
                        subprocess.Popen(["open", path])
                    else:
                        subprocess.Popen(["xdg-open", path])
                    return
                except Exception as e:
                    messagebox.showerror("Erreur", f"Impossible d'ouvrir:\n{e}")
                    return
        messagebox.showwarning("Fichier introuvable",
                               f"Impossible de trouver:\n{doc_name}")
