# Pyxel-Push
import pyxel  

LEVEL = [
    "#####",
    "#@ .#",
    "##$ #",
    "#####",
]

# COORDONNEES (u, v) DANS LA BANQUE 0

SPRITES = {
    "#": (8, 8),  # mur : carré gris
    " ": (0, 0),  # sol : fond bleu
    "@": (0, 8),  # joueur : visage
    "$": (8, 0),  # caisse : PROVISOIRE, à remplacer
    ".": (8, 0),  # cible : PROVISOIRE, à remplacer
}

def draw_level(level):
    for row_index, row in enumerate(level):      # y : la ligne
        for col_index, char in enumerate(row):   # x : la colonne
            x = col_index * 8
            y = row_index * 8
            u, v = SPRITES[char]
            pyxel.blt(x, y, 0, u, v, 8, 8) 


class App:
    def __init__(self):
        pyxel.init(160,120 , title= "Pyxel Push")
        self.selection = 0       # option séléctionnée : 0 = Jouer, 1 = Quitter 
        self.ecran = "menu"      # écran affiché au départ
        pyxel.run(self.update, self.draw)


    def update(self):
        if self.ecran == "menu":

            #DEPLACER LA SELECTION
            if pyxel.btnp(pyxel.KEY_UP):
                self.selection = max(0, self.selection - 1) % 2

            if pyxel.btnp(pyxel.KEY_DOWN):
                self.selection = min(1, self.selection + 1) % 2

            #VALIDER LE CHOIX    
            if pyxel.btnp(pyxel.KEY_RETURN):
                if self.selection == 0:
                    self.ecran = "jeu"
                else:
                    pyxel.quit()

        elif self.ecran == "jeu":
                     
            if pyxel.btnp(pyxel.KEY_ESCAPE): # retourner au menu avec ESC
                self.ecran = "menu"
            

    def draw(self):
        pyxel.cls(0)

        if self.ecran == "menu":
            # TITRE
            pyxel.text(55, 41, "Pyxel Push", 5)

            # FLECHE JAUNE
            pyxel.text(50, 60 + self.selection * 10, ">", 10)

            # OPTIONS
            pyxel.text(60, 60, "Jouer", 7)
            pyxel.text(60, 70, "Quitter", 7)

        elif self.ecran == "jeu":
            pyxel.text(60, 60, "Bonne Partie !", 7)
            pyxel.text(60, 70, "ECHAP : RETOUR", 7)

        

App()


