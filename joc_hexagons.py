"""
Joc d'hexàgons: trihexes i tetrahexes sobre un tauler triangular Tn.

Provem totes les partides possibles i responem, per a cada cas:
  a) el mínim de jugades d'una partida
  b) el màxim de jugades d'una partida
  c) si algun jugador té una estratègia guanyadora

Numerem els hexàgons per (fila, posició): la fila 1 és la de dalt i
la posició 1 és la de més a l'esquerra.
"""
from functools import cache

import matplotlib.pyplot as plt
from matplotlib.patches import RegularPolygon


# --- El tauler i les peces ---------------------------------------------------

def caselles(n):
    """Tots els hexàgons d'un tauler Tn."""
    return [(f, p) for f in range(1, n + 1) for p in range(1, f + 1)]


# Formes de les peces, com a desplaçaments (fila, posició) des d'un hexàgon.
# Cada peça es pot posar de dues maneres.
TRIHEXA = [
    [(0, 0), (1, 0), (1, 1)],            # triangle que apunta amunt
    [(0, 0), (0, 1), (1, 1)],            # triangle que apunta avall
]
TETRAHEXA = [
    [(0, 0), (0, 1), (1, 0), (-1, -1)],  # centre + tres veïns alterns
    [(0, 0), (1, 1), (0, -1), (-1, 0)],  # l'altra orientació
]


def posicions_de_peca(n, formes):
    """Totes les maneres de col·locar una peça dins del tauler."""
    tauler = set(caselles(n))
    posicions = []
    for f, p in tauler:
        for forma in formes:
            peca = frozenset((f + df, p + dp) for df, dp in forma)
            if peca <= tauler and peca not in posicions:
                posicions.append(peca)
    return posicions


# --- La resolució --------------------------------------------------------------

def resol(n, formes):
    peces = posicions_de_peca(n, formes)

    @cache
    def analitza(ocupades):
        """Des d'una posició (amb les caselles ocupades), retorna:
        - si el jugador que ha de moure pot guanyar
        - el mínim i el màxim de jugades que queden."""
        jugades = [peca for peca in peces if not peca & ocupades]
        if not jugades:
            return False, 0, 0          # no pot jugar: perd

        guanya, minim, maxim = False, 99, 0
        for peca in jugades:
            rival_guanya, mn, mx = analitza(ocupades | peca)
            if not rival_guanya:
                guanya = True           # deixem el rival sense sortida
            minim = min(minim, mn + 1)
            maxim = max(maxim, mx + 1)
        return guanya, minim, maxim

    buit = frozenset()
    guanya, minim, maxim = analitza(buit)

    # Si guanya el primer jugador: quines primeres jugades guanyen?
    bones = [peca for peca in peces if not analitza(peca)[0]]

    # Una partida on els dos juguen bé: el guanyador va per la via ràpida
    # i el perdedor intenta allargar-la.
    partida, ocupades = [], buit
    while True:
        jugades = [peca for peca in peces if not peca & ocupades]
        if not jugades:
            break
        if analitza(ocupades)[0]:
            guanyadores = [j for j in jugades if not analitza(ocupades | j)[0]]
            peca = min(guanyadores, key=lambda j: analitza(ocupades | j)[1])
        else:
            peca = max(jugades, key=lambda j: analitza(ocupades | j)[2])
        partida.append(peca)
        ocupades = ocupades | peca

    return minim, maxim, guanya, bones, partida


# --- Mostrar els resultats ---------------------------------------------------

def text(peca):
    return " ".join(f"({f},{p})" for f, p in sorted(peca))


def dibuixa(ax, n, partida, titol):
    """Dibuixa el tauler amb les peces numerades per ordre de jugada.
    1r jugador: puntejat (taronja). 2n jugador: ratllat (blau).
    Cada jugador alterna tres tons perquè es vegin bé les peces veïnes."""
    estils = [dict(facecolor="#fde3c0", hatch="..", edgecolor="#9a4f10"),
              dict(facecolor="#dce9f8", hatch="//", edgecolor="#174c80"),
              dict(facecolor="#f5b062", hatch="..", edgecolor="#9a4f10"),
              dict(facecolor="#86b0de", hatch="//", edgecolor="#174c80"),
              dict(facecolor="#fbcf98", hatch="..", edgecolor="#9a4f10"),
              dict(facecolor="#b5d0ee", hatch="//", edgecolor="#174c80")]

    def centre(f, p):
        return p - 1 - (f - 1) / 2, -(f - 1) * 0.866

    jugada = {casella: i for i, peca in enumerate(partida) for casella in peca}
    for f, p in caselles(n):
        i = jugada.get((f, p))
        estil = estils[i % 6] if i is not None else dict(facecolor="white", edgecolor="grey")
        ax.add_patch(RegularPolygon(centre(f, p), 6, radius=0.57, **estil))

    for i, peca in enumerate(partida):
        xs, ys = zip(*(centre(f, p) for f, p in peca))
        ax.text(sum(xs) / len(xs), sum(ys) / len(ys), i + 1, ha="center", va="center",
                fontweight="bold", bbox=dict(boxstyle="circle", facecolor="white"))

    ax.set_title(titol)
    ax.set_xlim(-3.3, 3.3)              # mateixa escala per a tots els taulers
    ax.set_ylim(-5.2, 0.8)
    ax.set_aspect("equal")
    ax.axis("off")


casos = [
    ("Cas 1: T4 amb trihexes", 4, TRIHEXA),
    ("Cas 2: T6 amb trihexes", 6, TRIHEXA),
    ("Cas 3: T6 amb tetrahexes", 6, TETRAHEXA),
]

fig, eixos = plt.subplots(1, len(casos), figsize=(13, 5))

for (nom, n, formes), ax in zip(casos, eixos):
    minim, maxim, guanya, bones, partida = resol(n, formes)

    print(nom)
    print(f"  a) Mínim de jugades: {minim}")
    print(f"  b) Màxim de jugades: {maxim}")
    if guanya:
        print("  c) Guanya el 1r jugador si comença amb:")
        for peca in bones:
            print("       ", text(peca))
    else:
        print("  c) Guanya el 2n jugador, jugui on jugui el 1r.")
    print()

    dibuixa(ax, n, partida, f"{nom}\n(partida amb joc òptim)")

fig.subplots_adjust(left=0.01, right=0.99, top=0.85, bottom=0.02)
fig.savefig("partides.png", dpi=150)
print("Figura desada a partides.png")
