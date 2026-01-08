"""Programme pour l'analyse des mots de la langue française"""
#### Imports et définition des variables globales

import random
from collections import Counter

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")

#### Fonctions secondaires

def read_data(filename):
    """
    >>> mots = read_data(FILENAME)
    >>> isinstance(mots, list)
    True
    >>> len(mots)
    336531
    >>> mots[1]
    'à'
    >>> mots[328570]
    'vaincre'
    >>> mots[290761]
    'sans'
    >>> mots[233574]
    'péril'
    >>> mots[221712]
    'on'
    >>> mots[324539]
    'triomphe'
    >>> mots[290761]
    'sans'
    >>> mots[166128]
    'gloire'
    """
    with open(filename, 'r', encoding='utf-8') as f:
        return [ligne.strip() for ligne in f]


def ensemble_mots(filename):
    """retourne les mots contenus dans filename

    Args:
        filename (str): nom du fichier

    Returns:
        list: la liste des mots

    >>> mots = ensemble_mots(FILENAME)
    >>> isinstance(mots, set)
    True
    >>> len(mots)
    336531
    >>> "glomérules" in mots
    True
    >>> "glycosudrique" in mots
    False
    """
    return set(read_data(filename))


def mots_de_n_lettres(mots, n):
    """retourne le sous ensemble des mots de n lettres

    Args:
        mots (set): ensemble de mots
        n (int): nombre de lettres

    Returns:
        set: sous ensemble des mots de n lettres

    >>> mots = ensemble_mots(FILENAME)
    >>> m15 = mots_de_n_lettres(mots, 15)
    >>> isinstance(m15, set)
    True
    >>> len(m15)
    8730
    >>> list({ len(mots_de_n_lettres(mots,i)) for i in range(15,26)})
    [4418, 2, 4, 2120, 42, 11, 205, 977, 437, 8730, 94]
    >>> sorted(list(mots_de_n_lettres(mots,23)))[0]
    'constitutionnalisassent'
    >>> sorted(list(mots_de_n_lettres(mots,24)))
    ['constitutionnalisassions', 'constitutionnaliseraient', 'hospitalo-universitaires', 'oto-rhino-laryngologiste']
    >>> sorted(list(mots_de_n_lettres(mots,25)))
    ['anticonstitutionnellement', 'oto-rhino-laryngologistes']
    """
    return {m for m in mots if len(m) == n}


def mots_avec(mots, s):
    """retourne le sous ensemble des mots incluant la lettre l

    Args:
        mots (set): ensemble de mots
        s (str): chaine de caractères à inclure

    Returns:
        set: sous ensemble des mots incluant la chaine de caractères s

    >>> mots = ensemble_mots(FILENAME)
    >>> mk = mots_avec(mots, 'k')
    >>> isinstance(mk, set)
    True
    >>> len(mk)
    1621
    >>> sorted(list(mk))[35:74:7]
    ['ankyloseraient', 'ankyloserons', 'ankylostome', 'ankylosée', 'ashkénaze', 'bachi-bouzouks']
    >>> sorted(list(mk))[147:359:38]
    ['black', 'blackboulèrent', 'cheikhs', 'cokéfierais', 'dock', 'dénickeliez']
    >>> sorted(list(mk))[999::122]
    ['képi', 'nickela', 'parkérisiez', 'semi-coke', 'stockais', 'week-end']
    """ 
    return {m for m in mots if s in m}

def cherche1(mots, start, stop, n):
    """retourne le sous ensemble des mots de n lettres commençant par start et finissant par stop

    Args:
        mots (set): ensemble de mots
        start (str): première lettre
        stop (str): dernière lettre
        n (int): nombre de lettres

    Returns:
        set: sous ensemble des mots de n lettres commençant par start et finissant par stop

    >>> mots = ensemble_mots(FILENAME)
    >>> m_z = cherche1(mots, 'z', 'z', 7)
    >>> isinstance(m_z, set)
    True
    >>> len(m_z)
    10
    >>> sorted(list(m_z))[4:7]
    ['zinguez', 'zippiez', 'zonerez']
    """
    return {m for m in mots if len(m) == n and m.startswith(start) and m.endswith(stop)}

def cherche2(mots, lstart, lmid, lstop, nmin, nmax):
    """effectue une recherche complexe dans un ensemble de mots

    Args:
        mots (set): ensemble de mots
        lstart (list): liste des préfixes
        lmid (list): liste des chaines de caractères intermédiaires
        lstop (list): liste des suffixes
        nmin (int): nombre de lettres minimum
        nmax (int): nombre de lettres maximum

    Returns:
        set: retourne le sous ensemble des mots commençant par une chaine présente dans lstart

    >>> mots = ensemble_mots(FILENAME)
    >>> mab17ez = cherche2(mots, 'a', 'b', 'z', 16, 16)
    >>> isinstance(mab17ez, set)
    True
    >>> len(mab17ez)
    1
    >>> mab17ez
    {'alphabétisassiez'}
    """
    resultat = set()
    for m in mots:
        if nmin <= len(m) <= nmax:
            if any(m.startswith(s) for s in lstart):
                if any(m.endswith(s) for s in lstop):
                    for mid in lmid:
                        if mid in m[1:-1]:
                            resultat.add(m)
                            break
    return resultat


def main():
    """notre programme principal"""
    # Lecture des données
    mots_liste = read_data(FILENAME)
    print("Mots aux positions spécifiées:")
    positions = [24499, 28281, 57305, 118091, 199316, 223435, 336455]
    for pos in positions:
        if pos < len(mots_liste):
            print(f"Position {pos}: {mots_liste[pos]}")
    # Ensemble des mots
    ens = ensemble_mots(FILENAME)
    print("\nPrésence des mots:")
    test_mots = ["chronophage", "procrastinateur", "dangerosité", "gratifiant"]
    for mot in test_mots:
        print(f"{mot}: {'présent' if mot in ens else 'absent'}")
    # Mots de 7 lettres
    m7 = mots_de_n_lettres(ens, 7)
    print(f"\nNombre de mots de 7 lettres: {len(m7)}")
    print("Échantillon:", random.sample(list(m7), 5))
    # Mots avec 'k'
    mk = mots_avec(ens, 'k')
    print(f"\nNombre de mots contenant 'k': {len(mk)}")
    print("Échantillon:", random.sample(list(mk), 5))
    # Mots avec 'oo'
    moo = mots_avec(ens, 'oo')
    print(f"\nNombre de mots contenant 'oo': {len(moo)}")
    print("Échantillon:", random.sample(list(moo), 5))
    # Recherche 1: 14 lettres commençant par 'z'
    mz14 = cherche1(ens, 'z', '', 14)
    print(f"\nMots de 14 lettres commençant par 'z': {mz14}")
    # 18 lettres se terminant par 'z'
    m18z = cherche1(ens, '', 'z', 18)
    print(f"Mots de 18 lettres se terminant par 'z': {m18z}")
    # 17 lettres commençant par 'sur', se terminant par 'ons' et contenant 'x'
    msur17onsx = cherche1(ens, 'sur', 'ons', 17)
    msur17onsx = mots_avec(msur17onsx, 'x')
    print(f"Mots de 17 lettres commençant par 'sur', se terminant par 'ons' et contenant 'x': {msur17onsx}")
    # Recherche 2: 8 à 12 lettres commençant par consonne, se terminant par voyelle
    # Assuming lstop = VOYELLES
    mcons_voy = cherche2(ens, CONSONNES, [], VOYELLES, 8, 12)
    print(f"\nNombre de mots de 8 à 12 lettres commençant par consonne et se terminant par voyelle: {len(mcons_voy)}")
    print("Échantillon:", random.sample(list(mcons_voy), min(5, len(mcons_voy))))
    # Distribution des longueurs
    longueurs = [len(mot) for mot in ens]
    count_long = Counter(longueurs)
    print("\nDistribution des longueurs de mots:")
    for l in sorted(count_long):
        print(f"Longueur {l}: {count_long[l]} mots")



if __name__ == "__main__":
    main()
