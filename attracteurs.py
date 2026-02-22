from classes import *
from fonctions_genere_graphes import *
import random






## fonctions du cours 
def reverse_graph(g):
    g2 = graph_d()
    for e in g.adj:
        for f in g.adj[e]:
            if f not in g2.adj:
                g2.adj[f] = {e}
            else:
                g2.adj[f].add(e)
    return g2


def dico_degres(g):
    res = dict()
    for e in g.adj:
        res[e] = len(g.adj[e])
    return res


def marque_et_propage(s, d, B, S1, attracteur, n):
    """
    - s : état gagnant à traiter
    - d : dict(e -> nb de successeurs *restants* hors attracteur)
    - B : prédécesseurs inversés
    - S1 : positions (ouvertes) du joueur courant
    - attracteur : dict global que l’on remplit
    - n : distance (niveau) dans l’attracteur
    """
    if s in attracteur:
        return
    attracteur[s] = n

    for v in B[s]:
        if v in S1:
            # Position du joueur courant : UN successeur suffit
            #marque_et_propage(v, d.copy(), B, S1, attracteur, n+1)
            marque_et_propage(v, d, B, S1, attracteur, n+1)

        else:
            # Position de l’adversaire : TOUS les successeurs doivent être dans l’attracteur
            d[v] -= 1
            if d[v] == 0:
                marque_et_propage(v, d, B, S1, attracteur, n+1)

def calculeAttracteurs(g, S1, V1):
    """
    g : graph_d complet
    S1 : set des positions où c'est au joueur courant de jouer
    V1 : set des positions gagnantes de ce joueur
    retourne dict état -> distance minimale à la victoire
    """
    B = reverse_graph(g).adj
    attracteur = {}
    for e in V1:
        # On repart toujours d'un degré *vierge*
        d0 = dico_degres(g)
        marque_et_propage(e, d0, B, S1, attracteur, 0)
    return attracteur




## fonciton du cours mais améliorée 
def strategie(g, attr0, attr1, s):
    """
    g           : graph_d
    attr0  : attracteur du robot 
    attr1    : attracteur de l'adversaire
    s           : état actuel (tuple de 9 cases, avec None pour uen case vide, "X" et "O" pour les pions 
    renvoie le meilleur coup 
    """
    fils = list(g.voisins(s)) ## on calcule les coups possibles ie les fils de la position actuelle de l'arbre des parties possibles 


    if s in attr0: # situation 1 : si l'état actuel du jeu est dans l'attracteur du joueur qui utilise la stratégie : on prend le coup possible le plus proche de la victoire
##        print("le joueur actuel est dans son attracteur ! ")

        coups_possibles = list()
        valeurs_coups_possibles = list()
        for v in g.voisins(s) :
            if v in attr0 and attr0[v] < attr0[s] : ## on cherche tous les coups possibles qui nous approchent de notre victoire
                coups_possibles.append(v)
                valeurs_coups_possibles.append(attr0[v])
        indice_meilleure_valeur = valeurs_coups_possibles.index(min(valeurs_coups_possibles)) ## on prend ensuite le min parmi tous ces coups qui nous rapprochent de la victoire
        return coups_possibles[indice_meilleure_valeur]
                

    # situation 2 : l'état du jeu est dans l'attracteur de l'adversaire : on prend le coup (qui restera dans l'attracteur du joueur adverse) qui éloigne le plus de la victoire adverse
    if s in attr1: # si on est dans l'attracteur de l'adversaire :
##        print("le joueur actuel est dans l'attracteur de l'adversaire ! ")
        coups_possibles = list()
        valeurs_coups_possibles = list()

        for v in g.voisins(s) :
            if v in attr1 and attr1[v] > attr1[s] : ## on essaie de trouver un coup possible à une distance de la victoire de l'adversaire plus élevée que la position actuelle
                coups_possibles.append(v)
                valeurs_coups_possibles.append(attr0[v])
        indice_meilleure_valeur = valeurs_coups_possibles.index(max(valeurs_coups_possibles)) ## on prend ensuite le max parmi les coups qui nous éloignent de la défaite 
        return coups_possibles[indice_meilleure_valeur]
              

    # situation 3 : on est dans une zone qui n'est ni défaite ni victoire, donc on joue aléatoirement
    ## remarque : on remarque que la plupart des coups ne sont dans aucun des attracteurs 
    coup_sans_risque = [v for v in g.voisins(s) if v not in attr1] ## on essaie de trouver des coups possibles qui ne nous font pas aller chez l'adversaire 
    if len(coup_sans_risque) > 0 :  
        return random.choice(coup_sans_risque) ## on joue aléatoirement parmi les coups sans risque
    
    return random.choice(g.voisins(s)) ## si vraiment on ne peut pas jouer de coup qui ne nous mettent pas dans l'attractur de l'adversaire, et qu'on était ni dans l'attracteur de l'adversaire, ni dans le notre 


