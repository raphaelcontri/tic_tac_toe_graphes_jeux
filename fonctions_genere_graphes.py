from attracteurs import *
from classes import *





def etat_victoire(plateau):
    """
    fonction qu irenvoie juste si un état du jeu (un tuple de pions ou de cases vides) représente un état gagnant du jeu, pour n'importe quel joueur .
    input : plateau : un tuple de 9 données, None poiur case vide, "X" et "O" pour les pions
    output : un couple contenant un booléan vrai si l'état est un état de victoire, et un tuple de 3 valeurs indiquant le numéro des cases victoire (None si pas de victoire)
    """
    if plateau[0] is not None and plateau[0] == plateau[4] == plateau[8]:
        return True, (0, 4, 8)
    elif plateau[2] is not None and plateau[2] == plateau[4] == plateau[6]:
        return True, (2, 4, 6)
    elif plateau[0] is not None and plateau[0] == plateau[3] == plateau[6]:
        return True, (0, 3, 6)
    elif plateau[1] is not None and plateau[1] == plateau[4] == plateau[7]:
        return True, (1, 4, 7)
    elif plateau[2] is not None and plateau[2] == plateau[5] == plateau[8]:
        return True, (2, 5, 8)
    elif plateau[0] is not None and plateau[0] == plateau[1] == plateau[2]:
        return True, (0, 1, 2)
    elif plateau[3] is not None and plateau[3] == plateau[4] == plateau[5]:
        return True, (3, 4, 5)
    elif plateau[6] is not None and plateau[6] == plateau[7] == plateau[8]:
        return True, (6, 7, 8)
    else:
        return False, None

def etat_victoire2(plateau, symbole):
    """
    Fonction qui prend en argument un tuple qui représente un plateau, et un
    symbole soit "X" soit "O" et qui renvoie True si le plateau est gagnant pour le symbole donné
    et False sinon.
    """
    if plateau[0] == symbole and plateau[4] == symbole and plateau[8] == symbole:
        return True
    elif plateau[2] == symbole and plateau[4] == symbole and plateau[6] == symbole:
        return True
    elif plateau[0] == symbole and plateau[3] == symbole and plateau[6] == symbole:
        return True
    elif plateau[1] == symbole and plateau[4] == symbole and plateau[7] == symbole:
        return True
    elif plateau[2] == symbole and plateau[5] == symbole and plateau[8] == symbole:
        return True
    elif plateau[0] == symbole and plateau[1] == symbole and plateau[2] == symbole:
        return True
    elif plateau[3] == symbole and plateau[4] == symbole and plateau[5] == symbole:
        return True
    elif plateau[6] == symbole and plateau[7] == symbole and plateau[8] == symbole:
        return True
    else:
        return False


def match_nul(plateau):
    """
    Fonction qui prend en argument un plateau qui est un tuple et qui renvoie True
    si le plateau est un match nul et False sinon
    """
    for i in range (len(plateau)):
        if plateau[i] == None:
            return False
    if not etat_victoire(plateau)[0]:
        return True
    else : 
        return False

 

def toutes_combinaisons(plateau, symbole):
    """ fonction qui renvoie otus les coups possibles à partir d'une position dans le jeu
    input : le plateau tuplede 9 cases et le symbole du joueur acuel : "X" ou "O"
    output : une liste de tuples de 9 cases (liste de coups possibles)
    """
    liste = list(plateau)
    renvoi = []
    for i in range(len(plateau)):
        if liste[i] is None:
            new = liste.copy()
            new[i] = symbole
            renvoi.append(tuple(new))
    return renvoi


def genere_graphe(joueur_courant, plateau = tuple([None for i in range(9)]), graphe = None, victoireX = None, victoireO = None, controleX = None, controleO = None, vus = None) :
    """
    fonction récursive qui permet de générer le graphe de toutes les parties possibles
    on l'appelle une seule fois en début de chaque partie 
    input :
    - joueur_courant : "X" ou "O", suivant a qui c'est de jouer (dans les faits au final on n'utilise pas ce paramètre
    - plateau : un tuple (vide par défaut indiquant un plateau vide, pour le début de partie)
    - graphe : un graphe dictionnaire, None par d&faut, qui est créé au premier appel récursif
    VictoireX, victoireO, controleX, controleO : des sets qui contiennent les ensembles de victoire et de positions controllées par les différents hjoueurs
    vus : un set qui contient les noeuds visités du graphe (pour éviter de visiter plusieurs fois le même noeud


    output :
    - le graphe qui contient toutes les parties possibles
    - victoireX, victoireO, controleX, controleO, comme décrit dans les input
    """
    if graphe is None:
        graphe = graph_d()
        graphe.ajouter_sommet(plateau)
        victoireX = []
        victoireO = []
        controleX = []
        controleO = []
        vus = set()

    if plateau in vus: ## cas de base : si le plateau de jeu est visité, on ne le revisite pas de nouveau et on renvoie les données qui nous intéressent 
        return graphe, victoireX, victoireO, controleX, controleO

    vus.add(plateau)  # on met e plateau en cours d'analyse dans le set vus

    ## ensuit, on mt a jour les sets en construction 

    if joueur_courant == "X":
        controleX.append(plateau)
    else:
        controleO.append(plateau)

    if etat_victoire2(plateau, "X"): # on s'arrête dans l'appel si on est dans un état de victoire  ou de match nul
        victoireX.append(plateau)
        return graphe, victoireX, victoireO, controleX, controleO
    if etat_victoire2(plateau, "O"):
        victoireO.append(plateau)
        return graphe, victoireX, victoireO, controleX, controleO
    if match_nul(plateau):
        return graphe, victoireX, victoireO, controleX, controleO


    ## on regarde les coups possibles...
    coups_possibles = toutes_combinaisons(plateau, joueur_courant)
    prochain_joueur = "O" if joueur_courant == "X" else "X"


    ## ... et ensutie on appelle la fonction genere_graphe sur tous ces coups possibles 
    for coup in coups_possibles:
        if coup not in graphe.adj:
            graphe.ajouter_sommet(coup) # on construit le grpahe 
        graphe.ajouter_noeud(plateau, coup)
##        graphe, victoireX, victoireO, controleX, controleO = genere_graphe(prochain_joueur, coup, graphe, victoireX, victoireO, controleX, controleO, vus)
        appel_recursif = genere_graphe(prochain_joueur, coup, graphe, victoireX, victoireO, controleX, controleO, vus) ## et on effectuel l'appel récursif 
        graphe = appel_recursif[0]
        victoireX = appel_recursif[1]
        victoireO = appel_recursif[2]
        controleX = appel_recursif[3]
        controleO = appel_recursif[4]
        

    return graphe, victoireX, victoireO, controleX, controleO
