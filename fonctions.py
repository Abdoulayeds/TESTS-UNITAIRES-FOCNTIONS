def addition(a, b):
    """Fonction qui retourne la somme de deux nombres."""
    return a + b

def salutation(nom):
    """Fonction qui retourne un message de salutation."""
    return f"Bonjour, {nom}!"

def carre(x):
    """Fonction qui retourne le carré d'un nombre."""
    return x ** 2

def est_pair(n):
    """Fonction qui vérifie si un nombre est pair."""
    return n % 2 == 0

def soustraction(a, b):
    """Fonction qui retourne la différence de deux nombres."""
    return a - b

def division(a, b):
    """Fonction qui retourne la division de deux nombres."""
    if b == 0:
        raise ValueError("Division par zéro impossible")
    return a / b

def est_premier(n):
    """Fonction qui vérifie si un nombre est premier."""
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def factoriel(n):
    """Fonction qui retourne le factoriel d'un nombre."""
    if n < 0:
        raise ValueError("Le factoriel n'est défini que pour les nombres positifs")
    if n == 0 or n == 1:
        return 1
    resultat = 1
    for i in range(2, n + 1):
        resultat *= i
    return resultat

def trier(liste):
    """Fonction qui trie une liste en ordre croissant."""
    return sorted(liste)

import itertools

def permutations(liste):
    """Fonction qui retourne toutes les permutations d'une liste."""
    return list(itertools.permutations(liste))

def moyenne(liste):
    """Fonction qui calcule la moyenne d'une liste de nombres."""
    if not liste:
        raise ValueError("La liste ne peut pas être vide")
    return sum(liste) / len(liste)

def puissance(base, exp):
    """Fonction qui calcule la puissance d'un nombre."""
    return base ** exp