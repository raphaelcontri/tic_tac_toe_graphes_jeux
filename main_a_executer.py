############################### EXECUTER CE FICHIER, LE JEU SE LANCERA TOUT SEUL ##########################################
#### Par Lia Biscafé et Raphaël Contri
from pygame.locals import *
import pygame
from attracteurs import *
from fonctions_genere_graphes import *
import sys
import time

def updatemap2(plateau_data, screen, victoire=None): ## a mieux commenter 
    """
    Affiche le plateau de jeu 3x3 et dessine les O/X en gris selon le tuple plateau_data.
    Si victoire est un tuple de 3 indices, trace une ligne rouge sur la combinaison gagnante.

    input :
    - plateau_data : dont les composantes sont soit des None (case vide), soit des "X", soit des "O"
    - screen : l'écran pygame
    - victoire : un tuple optionnel de trois éléments indiquant les positions des pions gagnants.
                 Permet d'afficher une ligne rouge indiquant qui a gagné.

    output : pas de return mais la fonction permet d'afficher
    """

    pygame.init()



    # Taille d'une case 
    taille_case = 200
    taille_plateau = 3
    taille_fenêtre = (taille_case * taille_plateau, taille_case * taille_plateau)

    # couleurs 
    gris = (160, 160, 160)
    rouge = (255, 0, 0)

    # on réinitialise l'écran 
    background = pygame.image.load("images/blue_background.png")  # Mets ici le chemin correct
    background = pygame.transform.scale(background, (taille_fenêtre[0], taille_fenêtre[1]))  # Optionnel : adapter à la taille de la fenêtre
    screen.blit(background, (0, 0))
    star = pygame.image.load("images/star.png")
    star = pygame.transform.scale(star, (taille_case, taille_case))
    circle = pygame.image.load("images/circle.png")
    circle = pygame.transform.scale(circle, (taille_case, taille_case))



    # # dessin de la grille 

    pygame.draw.line(screen, (0, 0, 0), (0, 1 * taille_case), (taille_fenêtre[0], 1 * taille_case), 5)
    pygame.draw.line(screen, (0, 0, 0), (0, 2 * taille_case), (taille_fenêtre[0], 2 * taille_case), 5)
    pygame.draw.line(screen, (0, 0, 0), (1 * taille_case, 0), (1 * taille_case, taille_fenêtre[1]), 5)
    pygame.draw.line(screen, (0, 0, 0), (2 * taille_case, 0), (2 * taille_case, taille_fenêtre[1]), 5)

    ## dessin des pions 
    for i in range(len(plateau_data)):
        e = plateau_data[i]

        # On calcule la colonne et la ligne de la case
        colonne = i % 3  # 0, 1 ou 2
        ligne = i // 3   # 0, 1 ou 2

        # On calcule les coordonnées du pointeur sur le plateau
        x = colonne * taille_case
        y = ligne * taille_case

        centre_x = x + taille_case // 2
        centre_y = y + taille_case // 2

        # Si c'est un "O", on dessine un cercle gris
        if e == "O":
            screen.blit(circle, (x, y))

        # Si c'est un "X", on dessine deux lignes en croix
        elif e == "X":
            screen.blit(star, (x, y))


    ## tracés particuliers : en fon de partie on trace une ligne rouge pour indiquer ou est ce que un des joueurs a gagné, et on affiche aussi du texte (genre "match nul", "les croix / cercles ont gagné"

    # Si un joueur a gagné, on trace une ligne rouge
    if victoire is not None and isinstance(victoire, tuple):
        


        # Coordonnées du centre de la case du premier pion gagnant
        x1 = (victoire[0] %3) * taille_case + taille_case// 2
        y1 = (victoire[0] // 3)* taille_case + taille_case//2

        # Coordonnées du dernier pion gagnant
        x2 = (victoire[2] % 3) *taille_case + taille_case // 2
        y2 = (victoire[2] // 3) * taille_case+ taille_case // 2

        # Ligne rouge entre les deux extrémités
        pygame.draw.line(screen, rouge, (x1, y1), (x2, y2), 10)

        # on affiche ensuite le texte qui indique qui a gagné
        # Couleurs
 


        font = pygame.font.SysFont(None, 60)  ## on crée la police 
        if plateau_data[victoire[0]] == "O" :
            text = font.render("Les cercles ont gagné ! ", True, (255, 255, 255))
        else :
            text = font.render("Les étoiles ont gagné ! ", True, (255, 255, 255))

        # Pour centrer le texte
        text_rect = text.get_rect(center=(taille_fenêtre[0] // 2, taille_fenêtre[1] // 2))
        screen.blit(text, text_rect)

    elif victoire == "match nul" :



        font = pygame.font.SysFont(None, 60)
        text = font.render("Match nul  !", True, (255, 0, 0))

        text_rect = text.get_rect(center=(taille_fenêtre[0] // 2, taille_fenêtre[1] // 2))
        screen.blit(text, text_rect)

    pygame.display.flip()


def jeu(screen, plateau_data, donnees_graphe, attracteurs) :
    """ fonction "corps" du jeu :
    mode en paramètre indique si on est en joueur contre robot ou robot contre robot
    fonction qui fait se dérouler une partie, qui n'est pas run (run gère aussi l'affichage du menu principal)
    joueur est utilisé uniquement en mode ordi contre joueur et indique qui commence (joueur == True indique que c'est le joueur qui commence)
    donnees_graphe est un tuple qui contient dans l'ordre graphe_tic_tac_toe, etats_victoire_joueur1, etats_victoire_joueur2, etats_joueur1, etats_joueur2
    attracteurs est un tuple qui contient (attr1, attr2)
    """
    ## initialisation pygame : 
    ## permet de lancer le jeu :

    ## il es tvrai qu'on aurait pu utuliser aussi des variables locales mais sur le moment on a trouvé que c'était plus simple d'utiliser des variables globales, car on ne sait pas trop comment pygame fonctionne et si les fonctions qui affichent à l'écran ne pourraient pas bugger si on leur fait faire des return
    
    global mode
    global joueur
    updatemap2(plateau_data, screen)
    pygame.display.set_caption("Tic Tac Toe")






    #####################################################################################################################################################################################
    ##########################################################################        MODE JEU HUMAIN CONTRE ROBOT  #####################################################################
    #####################################################################################################################################################################################
    if mode == "jvc" : # si c'est jvc alors c'est joueur contre ordinateur :
        ## on initialise les variables liées à l'ordinateur :
        graphe_tic_tac_toe, etats_victoire_joueur1, etats_victoire_joueur2, etats_joueur1, etats_joueur2 = donnees_graphe # le paramètre "X" ne change rien au final, dans tous les cas on applique genere_graphe à un plateau vide

        ## on a besoin de calculer les deux attracteurs pour l'usage de la fonction strategie() qui permet de calculer le meilleur coup pour le robot 
        attr1, attr2 = attracteurs

        
        victoire = False

        while victoire is False :
            if joueur : ## si c'est au tour du joueur humain :

                ## on vérifie tout d'abord qu'on n'est pas dans une position de fin de partie (auquel cas on affiche ou non où est ce que ka victoire s'est effectuée, on met victoire a True (stoppe la boucle), et on met mode à None
                ## on attend trois secondes le temps de voir le plateau de fin de partie 
                if etat_victoire(plateau_data)[0] : # on vérifie tout d'abord que ce n'est pas une position de victoire 
                        mode = None
                        victoire = True
##                        print("victoire !")
                        updatemap2(plateau_data, screen, etat_victoire(plateau_data)[1])
                        pygame.time.delay(3000)

                elif match_nul(plateau_data) :
##                    print("iiii")
                    mode = None
                    victoire = True
##                    print("match nul")
                    updatemap2(plateau_data, screen, "match nul")
                    pygame.time.delay(3000)


                ## si on n'est ni dans une victoire ni dans un match nul, le joueur humain peut jouer normalement
                else : 
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()
                            sys.exit()
                        if event.type == pygame.MOUSEBUTTONDOWN:
##                            if joueur : 
                            if event.button == 1:  # Clic gauche
                                x, y = event.pos # permet de récupérer la position du curseur dand la fenêtre de jeu

                                ## on récupère ensuite les numéros de la case 
                                taille_case = 200  
                                colonne = x // taille_case
                                ligne = y // taille_case



##                                if 0 <= ligne < 3 and 0 <= colonne < 3:  # Sécurité : clic dans la grille
                                
                                index = ligne * 3 + colonne # on récupère l'indice dans le tuple associé ) la case (ligne, colonne) par ce calcul
##                                print(f"Case cliquée : ({ligne}, {colonne}) → index {index}")

                                ## on regarde ensuite quel est le symbole associé au joueur
                                ## l'idée est que si il y a plus de O que de X et que c'est au joueur humain de jouer, alors le joueur humain joue avec les X. (j'avoue qu'on aurait pu stocker en début de partie le motif utiulisé par le joueur humain...)
                                nbO = list(plateau_data).count("O")
                                nbX = list(plateau_data).count("X")
                                if nbO >= nbX :
                                    motif = "X"
                                    antimotif = "O"
                                else :
                                    motif = "O"
                                    antimotif = "X"
                                if plateau_data[index] is None : ## on vérifie ici que le joueur essaie de jouer sur une case vide 
                                    plateau_data_tmp = list(plateau_data) # pour modifier ds tuples on les transforme en listes
                                    plateau_data_tmp[index] = motif
                                    plateau_data = tuple(plateau_data_tmp)
                                    joueur = False # on indique que ce n'est plus au joueur de jouer, c'est donc à l'ia de jouer 
                                    updatemap2(plateau_data, screen) # on update le plateau (purement visuel)

                                        
            if not joueur : ## si c'est à l'ia de jouer  (comme 5 lignes plus haut on avait mis joueur = False, alors forcément c'est à l'IA de jouer)

                ## on checke tout d'abord si on est dans un état final ou non 
                if etat_victoire(plateau_data)[0]:
                    mode = None
                    victoire = True
                    updatemap2(plateau_data, screen, etat_victoire(plateau_data)[1])
                    pygame.time.delay(3000)
##                    pygame.quit()
##                    break
##                    print("victoire")
                elif match_nul(plateau_data) :
                    mode = None
                    victoire = True
                    updatemap2(plateau_data, screen, "match nul")
                    pygame.time.delay(3000)
##                    pygame.quit()
##                    break
##                    print("match nul")


                else : # si le plateau n'est ni gagnant / perdant, ni match nul, alors 
                    pygame.time.delay(1500) ## faire en sorte que l'ia joue en deux secondes 

                    ## dans les paramètres de la fonction meilleur_coup, le premier attracteur est celui du robot

                    ## comme plus haut on quel motif le robot controle (un peu pas optimisé mais bon...)
                    if list(plateau_data).count("O") >= list(plateau_data).count("X") :
                        meilleur_coup = strategie(graphe_tic_tac_toe, attr1, attr2, plateau_data) ## suivant si le robot controle O ou X, pn doit bien faire attentionà ce qu'il joue le meileur coup pour lui, et non pas pour l'adversaire ! 
                    else :
                        meilleur_coup = strategie(graphe_tic_tac_toe, attr2, attr1, plateau_data)
##                    print("État actuel :", plateau_data)
##                    print("Meilleur coup :", meilleur_coup)
                    plateau_data_tmp = list(plateau_data)
                    plateau_data_tmp = meilleur_coup
                    plateau_data = tuple(plateau_data_tmp)
                    updatemap2(plateau_data, screen)
                    joueur = True # c'est bon le joueur peut jouer. En vrai je pense que c'est totalement inutile mdr
        pygame.quit()




    #####################################################################################################################################################################################
    ##########################################################################        MODE JEU ROBOT CONTRE ROBOT #######################################################################
    #####################################################################################################################################################################################
    if mode == "cvc" : ## alors on est dans le mode ordinateur vs ordinateur
##        graphe_tic_tac_toe, etats_victoire_joueur1, etats_victoire_joueur2, etats_joueur1, etats_joueur2 = genere_graphe("X") ## on calcule le graphe (en vrai on aurait du le faire en dehors de cette fonction, parce que là on le recalcule en début de chaque partie et ça prend du temps de calcul à chaque fois
##        
##
##        attr1 = calculeAttracteurs(graphe_tic_tac_toe, etats_joueur1, etats_victoire_joueur1) ## attracteur du robot 
##        attr2 = calculeAttracteurs(graphe_tic_tac_toe, etats_joueur2, etats_victoire_joueur2) ## attracteur du joueur
        graphe_tic_tac_toe, etats_victoire_joueur1, etats_victoire_joueur2, etats_joueur1, etats_joueur2 = donnees_graphe # le paramètre "X" ne change rien au final, dans tous les cas on applique genere_graphe à un plateau vide

        ## on a besoin de calculer les deux attracteurs pour l'usage de la fonction strategie() qui permet de calculer le meilleur coup pour le robot 
        attr1, attr2 = attracteurs
        victoire = False
        joueur = False # permet de savoir si c'est au robot ou au joueur de jouer
        while not victoire: ## victoire aurait davantage du s'appeler fin_de_partie, car la plupart du temps les robots terminent par match nul*
            ## je pense qu'on peut largement optimiser cette fonction en alternant les attr1 et attr2, et ne pas faire jouer les deux joueurs dans le même tour de boucle...
            ## on laisse quand même la possibilité de quitter la partie en cours de route
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()


            ## on vérifie que l'état actuel n'est pas un état terminal
            if etat_victoire(plateau_data)[0] or match_nul(plateau_data):
                victoire = True
                mode = None
                if match_nul(plateau_data) :
##                    print("match nul !!")
                    updatemap2(plateau_data, screen, "match nul")
                if etat_victoire(plateau_data)[0] :
                    updatemap2(plateau_data, screen, etat_victoire(plateau_data)[1])
                pygame.time.delay(3000)
                pygame.quit()
                break

            
            else: # Si non, alors les robots jouent 
                meilleur_coup = strategie(graphe_tic_tac_toe, attr1, attr2, plateau_data)
                plateau_data_tmp = list(plateau_data)
                plateau_data_tmp = meilleur_coup
                plateau_data = tuple(plateau_data_tmp)
                updatemap2(plateau_data, screen)
                pygame.time.delay(1500)
##                print("État actuel :", plateau_data)
##                print("Meilleur coup :", meilleur_coup)


                ## on revérifie bien qu'on n'est pas dans un état terminal pour le joueur 2. 
                if etat_victoire(plateau_data)[0] or match_nul(plateau_data):
                    victoire = True
                    mode = None
                    if match_nul(plateau_data) :
##                        print("match nul !!")
                        updatemap2(plateau_data, screen, "match nul")
                    if etat_victoire(plateau_data)[0] : 
                        updatemap2(plateau_data, screen, etat_victoire(plateau_data)[1])
                    pygame.time.delay(3000)
                    pygame.quit()
                    break
                else:
                    meilleur_coup = strategie(graphe_tic_tac_toe, attr2, attr1, plateau_data)
                    plateau_data_tmp = list(plateau_data)
                    plateau_data_tmp = meilleur_coup
                    plateau_data = tuple(plateau_data_tmp)
                    updatemap2(plateau_data, screen)
                    pygame.time.delay(1500)
##                    print("État actuel :", plateau_data)
##                    print("Meilleur coup :", meilleur_coup)


            
        

                
def affiche_menu_demarrage():
    """ Affiche le menu de démarrage avec différents boutons et permet de choisir le mode de jeu : joueur contre joueur, joueur contre machine, ou quitter.
    Renvoie le mode choisi : 'jvc', 'cvc' ou None (si quitter).
    """
    pygame.init()
    info = pygame.display.Info()
    screen_width = info.current_w
    screen_height = info.current_h
    global mode, jouer
    mode = None

    screen = pygame.display.set_mode((screen_width - 600, screen_height - 300))
    pygame.display.set_caption("Tic Tac Toe")

    
    background = pygame.image.load("images/fancy_background.png")  # Mets ici le chemin correct
    background = pygame.transform.scale(background, (screen_width, screen_height))  # Optionnel : adapter à la taille de la fenêtre


    screen_width, screen_height = screen.get_size()
    pygame.display.flip()

    continuer = True
    font = pygame.font.SysFont('Arial', 24)
    font2 = pygame.font.SysFont('Arial', 100)

    # Positions des boutons
    x_centre = (screen_width - 300) / 2
    y_jvc = ((screen_height - 100) / 2) + 150
    y_cvc = ((screen_height - 100) / 2)
    y_quitter = ((screen_height - 100) / 2) + 300

    couleur_jvc = (0, 0, 0)
    couleur_cvc = (0, 0, 0)
    couleur_quitter = (0, 0, 0)

    pointeur_touche = ""

    while continuer:
        screen_width, screen_height = screen.get_size()
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if pointeur_touche == "jvc":
                        mode = "jvc"
                        continuer = False
                    elif pointeur_touche == "cvc":
                        mode = "cvc"
                        continuer = False
                    elif pointeur_touche == "quitter":
                        mode = None
                        continuer = False
                        jouer = False

        ## on met a nour les couleurs si le curseur survole les boutons
        if x_centre <= mouse_pos[0] <= x_centre + 300:
            if y_jvc <= mouse_pos[1] <= y_jvc + 100:
                couleur_jvc = (123, 244, 23)
                pointeur_touche = "jvc"
            elif y_cvc <= mouse_pos[1] <= y_cvc + 100:
                couleur_cvc = (123, 244, 23)
                pointeur_touche = "cvc"
            elif y_quitter <= mouse_pos[1] <= y_quitter + 100:
                couleur_quitter = (255, 0, 0)
                pointeur_touche = "quitter"
            else:
                pointeur_touche = None
                couleur_jvc = (0, 0, 0)
                couleur_cvc = (0, 0, 0)
                couleur_quitter = (0, 0, 0)
        else:
            pointeur_touche = None
            couleur_jvc = (0, 0, 0)
            couleur_cvc = (0, 0, 0)
            couleur_quitter = (0, 0, 0)


        text = font2.render("TIC TAC TOE", True, (0, 0, 0))  # Blanc

        # Position du texte (centré)
        text_rect = text.get_rect(center=(screen_width // 2, screen_height // 2 - 200))

        screen.blit(background, (0, 0))
        screen.blit(text, text_rect)
        
        bouton("Joueur contre ordinateur", 2, 2, x_centre, y_jvc, screen, font, 300, 100, couleur_jvc, couleur_jvc)
        bouton("Ordinateur contre ordinateur", 2, 1.3, x_centre, y_cvc, screen, font, 300, 100, couleur_cvc, couleur_cvc)
        bouton("Quitter", 2, 2.5, x_centre, y_quitter, screen, font, 300, 100, couleur_quitter, couleur_quitter)

        pygame.display.flip()

    pygame.quit()
    return mode
                
                

def bouton(texte, position1, position2, pos_x_coin_sup_gauche, pos_y_coin_sup_gauche, screen, font, taille_longueur, taille_largeur, button_color, text_color):
    """
    Crée un bouton avec du texte centré.
    input :
    - texte : le texte a afficher sur le bouton 'un str)
    - position 1 et position 2 : pas des coordonnées, mais des sortees de positions par rapport au centre de la fenêtre (finalement paramètre inutilisé)
    
    - en effet on a préféré mettre directement les vraies coordonnées du bouton sur la fnêtre avec pos_y_coin_sup_gauche et pos_y_coin_sup_gauche
    - font : la police
    - taille longueur et taille_largeur : la taille des boutons en pixels
    - button color : la couleur des boutons '(un tuple de 3 valeurs comprises entre 0 et 255)
    texxte color : idem que button color et dans les faits le texte et le boutonont tojours les mêmes couleur s

    output : il n'y en a pas, à art l'affichage des boutons sur la fenêtre
    """

    rect_x = pos_x_coin_sup_gauche
    rect_y = pos_y_coin_sup_gauche

    ## on dessine et affiche le rectangle et le texte du bouton
    bouton1 = pygame.draw.rect(screen, button_color, (rect_x, rect_y, taille_longueur, taille_largeur), 4)
    text_surface = font.render(texte, True, text_color)
    text_width = text_surface.get_width()
    text_height = text_surface.get_height()
    text_x = rect_x + (taille_longueur - text_width) / 2
    text_y = rect_y + (taille_largeur - text_height) / 2
    screen.blit(text_surface, (text_x, text_y))







def choix_joueur_qui_commence() :
    """petite interface graphique pou le choix du joueur qui commence
    reprend le code du menu de démarrage """

    pygame.init()
    info = pygame.display.Info()
    screen_width = info.current_w
    screen_height = info.current_h  # Assurez-vous que screen_height est défini ici
    global joueur

    ## on importe l'arrière plan : 

    background = pygame.image.load("images/fancy_background.png")  # Mets ici le chemin correct
    background = pygame.transform.scale(background, (screen_width, screen_height))  # Optionnel : adapter à la taille de la fenêtre



    # Définir la taille de l'écran
    screen = pygame.display.set_mode((screen_width-600, screen_height-300))
    pygame.display.set_caption("Tic Tac Toe")

    screen_width, screen_height = screen.get_size()

    pygame.display.flip()
    continuer = True
    font = pygame.font.SysFont('Arial', 24)

    font2 = pygame.font.SysFont('Arial', 100)

    ## position des boutons :
    coin_sup_gauche_x_joueur_ordinateur = ((screen_width - 300) / 2)
    coin_sup_gauche_y_joueur_ordinateur = ((screen_height - 100) / 2)+150

    coin_sup_gauche_x_ordinateur_ordinateur = (screen_width - 300) / 2
    coin_sup_gauche_y_ordinateur_ordinateur = (screen_height - 100) / 2

    coin_sup_gauche_x_retour = (screen_width - 300) / 2
    coin_sup_gauche_y_retour = ((screen_height - 100) / 2) + 300

    ## couleur des boutons
    couleur_bouton_ordinateur_ordinateur = (0, 0, 0)
    couleur_bouton_joueur_ordinateur = (0, 0, 0)
    couleur_bouton_retour = (0, 0, 0)

    pointeur_touche = str()


    
    while continuer:
        screen_width, screen_height = screen.get_size()
        mouse_pos = pygame.mouse.get_pos() # pour vérifier si la souris passe au dessus dun bouton (afin de créer un effet visuel)


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: #Click gauche
                    if pointeur_touche == "ordi_commence" :
                        joueur = False
                        continuer = False
                        

                    elif pointeur_touche == "joueur_commence" :
                        continuer = False
                        joueur = True
                    elif pointeur_touche == "retour" :
                        joueur = None
                        print("joueur", joueur)
                        pygame.display.quit()
##                        affiche_menu_demarrage()
                        continuer = False

    
                        


        # modification de la couleur si la souris passe au dessus des boutons :
        # pour le mode joueur ordinateur :
        if mouse_pos[0] >= coin_sup_gauche_x_joueur_ordinateur and mouse_pos[0] <= coin_sup_gauche_x_joueur_ordinateur + 300 and mouse_pos[1] >= coin_sup_gauche_y_joueur_ordinateur and mouse_pos[1] <= coin_sup_gauche_y_joueur_ordinateur + 100 :
            couleur_bouton_joueur_ordinateur = (123, 244, 23)
            pointeur_touche = "ordi_commence"



        elif mouse_pos[0] >= coin_sup_gauche_x_ordinateur_ordinateur and mouse_pos[0] <= coin_sup_gauche_x_ordinateur_ordinateur + 300 and mouse_pos[1] >= coin_sup_gauche_y_ordinateur_ordinateur and mouse_pos[1] <= coin_sup_gauche_y_ordinateur_ordinateur + 100 :
            couleur_bouton_ordinateur_ordinateur = (123, 244, 23)
            pointeur_touche = "joueur_commence"

        elif mouse_pos[0] >= coin_sup_gauche_x_retour and mouse_pos[0] <= coin_sup_gauche_x_retour + 300 and mouse_pos[1] >= coin_sup_gauche_y_retour and mouse_pos[1] <= coin_sup_gauche_y_retour + 100:
            couleur_bouton_retour = (255, 0, 0)
            pointeur_touche = "retour"


        # pour le mode de jeu ordinateur vs ordinateur

        else :
            pointeur_touche = None
            couleur_bouton_ordinateur_ordinateur = (0, 0, 0)
            couleur_bouton_joueur_ordinateur = (0, 0, 0)
            couleur_bouton_retour = (0, 0, 0)

        # Effacer l'écran avant de redessiner
        if continuer :
            screen.blit(background, (0, 0))
            screen.blit(background, (0, 0))
            text = font2.render("Choisissez qui commence", True, (0, 0, 0))  # Blanc

            # Position du texte (centré)
            text_rect = text.get_rect(center=(screen_width // 2, screen_height // 2 - 200))


            screen.blit(text, text_rect)
            mode_joueur_ordinateur = bouton("L'ordinateur commence", 2, 2, ((screen_width - 300) / 2), ((screen_height - 100) / 2)+150, screen, font, 300, 100, couleur_bouton_joueur_ordinateur, couleur_bouton_joueur_ordinateur)
            mode_ordinateur_ordinateur = bouton("Le joueur commence", 2, 1.3, (screen_width - 300) / 2, (screen_height - 100) / 2, screen, font, 300, 100, couleur_bouton_ordinateur_ordinateur, couleur_bouton_ordinateur_ordinateur)
            retour = bouton("Retour", 2, 2, (screen_width - 300) / 2, ((screen_height - 100) / 2) + 300, screen, font, 300, 100, couleur_bouton_retour, couleur_bouton_retour)
            pygame.display.flip()
    pygame.quit()

    
mode = None
joueur = None
             
def run():
    global mode, joueur, jouer

    jouer = True
    start = time.time()
    print("calcul du graphe et des attracteurs...")
    donnees_graphe = genere_graphe("X") # le paramètre "X" ne change rien au final, dans tous les cas on applique genere_graphe à un plateau vide
    graphe_tic_tac_toe, etats_victoire_joueur1, etats_victoire_joueur2, etats_joueur1, etats_joueur2 = donnees_graphe
    ## on a besoin de calculer les deux attracteurs pour l'usage de la fonction strategie() qui permet de calculer le meilleur coup pour le robot 
    attr1 = calculeAttracteurs(graphe_tic_tac_toe, etats_joueur1, etats_victoire_joueur1) ## attracteur du robot 
    attr2 = calculeAttracteurs(graphe_tic_tac_toe, etats_joueur2, etats_victoire_joueur2) ## attracteur du joueur
    attracteurs = (attr1, attr2)
    end = time.time()
    print("...calcul terminé en ", round(end - start, 1), " secondes")


    while jouer:
        ## quand le mode (joueur contre ordinateuur ou ordinateur contre ordinateur), on affiche le menu principal
        if mode is None:
            affiche_menu_demarrage()

        ## si le mode joueur vs ordinateur a été choisi
        elif mode == "jvc":

            choix_joueur_qui_commence() ## on laisse la liberté au joueur humain de choisir qui commence 

            if joueur is None: ## la variable joueur indque qui commeence. Si joueur is None, alors cela signifie que le joueur es tretourné au menu principal
                affiche_menu_demarrage()
            else: # on démarre une partie avec le mode jvc et la bonne personne qui commence (la personne qui commence est une variable globale et n'est donc pas présente dans les paramètres de la fonction jeu
                jeu(pygame.display.set_mode((600, 600)), tuple([None for i in range(9)]), donnees_graphe, attracteurs)
                

        ## si le mode sélectioné est le mode ordi vs ordi : 
        elif mode == "cvc":
            jeu(pygame.display.set_mode((600, 600)), tuple([None for i in range(9)]), donnees_graphe, attracteurs)        # Vous pouvez ajouter un break ou une condition de sortie si besoin






##### EXECUTION #####

run()

