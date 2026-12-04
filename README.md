# 🔷 Joc d'hexàgons

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54) ![Matplotlib](https://img.shields.io/badge/Matplotlib-%23ffffff.svg?style=for-the-badge&logo=Matplotlib&logoColor=black)

Resolem per ordinador un joc d'estratègia per a dues persones sobre un tauler d'hexàgons. El programa prova **totes** les partides possibles i així sap exactament què passa a cada cas.

<p align="center">
  <img src="partides.png" alt="Partides amb joc òptim dels tres casos" width="100%">
</p>

## 🎲 El joc

Un tauler **Tn** és un tauler triangular d'hexàgons amb *n* files: la primera fila té 1 hexàgon, la segona 2, i així fins a la fila *n*, que en té *n*.

Cada jugador té les seves peces, unes puntejades i unes ratllades:

- 🔺 **Trihexa**: tres hexàgons que es toquen dos a dos (un triangle).
- ✳️ **Tetrahexa**: un hexàgon central amb tres veïns, en forma de Y.

Per torns, cada jugador col·loca una peça seva sense superposar-la amb cap peça ja col·locada. **Qui no pot col·locar cap peça perd.**

Hi ha tres casos:

1. Tauler T4 amb trihexes
2. Tauler T6 amb trihexes
3. Tauler T6 amb tetrahexes

I a cada cas volem saber:

- a) quin és el mínim de jugades d'una partida,
- b) quin és el màxim,
- c) si algun jugador té una estratègia guanyadora.

## 🏆 Resultats

| Cas | Tauler | Peça | a) Mínim | b) Màxim | c) Qui guanya |
|:---:|:---:|:---:|:---:|:---:|:---|
| 1 | T4 | trihexa | 2 | 3 | El **1r jugador** |
| 2 | T6 | trihexa | 4 | 6 | El **1r jugador** |
| 3 | T6 | tetrahexa | 2 | 3 | El **2n jugador** |

Anomenem cada hexàgon amb dos números (fila, posició): la fila 1 és la de dalt i la posició 1 és la de més a l'esquerra.

### Cas 1: T4 amb trihexes
El primer jugador guanya si tapa l'hexàgon del mig, el (3,2), amb un triangle que apunti avall. Per exemple, amb `(2,1) (2,2) (3,2)`. Després d'aquesta jugada, la partida dura sempre 3 jugades, i l'última la fa ell.

### Cas 2: T6 amb trihexes
El centre del tauler el formen tres hexàgons: (4,2), (4,3) i (5,3). El primer jugador guanya si comença amb un triangle que apunti amunt i en tapi dos. Per exemple, amb `(4,2) (5,2) (5,3)`. Si tots dos juguen bé, la partida dura 5 jugades.

### Cas 3: T6 amb tetrahexes
El centre d'una Y no pot anar a la vora del tauler, perquè els tres veïns hi han de cabre. Per tant, només hi ha 6 hexàgons possibles per al centre, i 12 maneres de col·locar una peça. Jugui on jugui el primer jugador, el segon sempre pot tancar la partida amb la segona jugada. **Guanya el segon.**

## ⚙️ Com funciona

El programa fa el mateix que faríem a mà, però sense cansar-se:

1. Fa la llista de totes les maneres de col·locar una peça al tauler.
2. Per a cada situació de la partida, prova totes les jugades possibles.
3. Un jugador **guanya** si té alguna jugada que deixa el rival en una situació perdedora.
4. Recorda les situacions que ja ha estudiat, per no repetir feina.

Tot plegat són unes 150 línies de Python i triga menys d'un segon.

## 🚀 Com executar-ho

Cal tenir Python 3 i Matplotlib:

```bash
pip install matplotlib
python3 joc_hexagons.py
```

Escriu els resultats per pantalla i desa la figura `partides.png`. A la figura, les peces del primer jugador són puntejades (taronja), les del segon ratllades (blau), i el número indica l'ordre de cada jugada.

## 📝 Dues notes sobre l'enunciat

- La regla diu que cada peça "cobreix exactament tres hexàgons", però una tetrahexa en cobreix **quatre**.
- En una tetrahexa no tots els hexàgons "es toquen dos a dos": els tres de fora només toquen el del mig.

## 📄 Llicència

Aquest projecte té llicència [MIT](LICENSE).
