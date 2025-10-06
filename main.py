#### Imports et définition des variables globales
''' Le module crée une liste de tuple contenant chaque caractere d'une chaine et leurs repetition'''

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de 
        caractères passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici
    l=[]
    if not s:
        return l
    p=s[0]
    n=1
    for i in range(1,len(s)):
        if s[i]==p:
            n+=1
        else:
            l.append((p,n))
            p=s[i]
            n=1
    l.append((p,n))
    return l


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de 
        caractères passée en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici

    # cas de base
    # recherche nombre de caractères identiques au premier
    # appel récursif
    if not s:
        return []
    p=s[0]
    n=1
    while n < len(s) and s[n] == p:
        n += 1
    return [(p, n)] + artcode_r(s[n:])

#### Fonction principale


def main():
    ''' Affiche chaque caractère et leur nombre de repetition'''
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
