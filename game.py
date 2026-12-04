import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
VARIABLES = ["weight","horsepower","cylinders"]
TARGET = "conso_l100km"

def train_ai(path="voitures.csv"):
    voitures = pd.read_csv(path)
    VARIABLES = ["weight","horsepower","cylinders"]
    X = voitures[VARIABLES]
    y = voitures["conso_l100km"]
    modele3 = LinearRegression()
    X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)
    modele3.fit(X_train, y_train)
   

    test = voitures.loc[X_test.index]
    return modele3, test




def read_propositions(text):
    texte_corrige = text.replace(",",".")
    try:
        nombre = float(texte_corrige)
    except ValueError:
        return None
    if nombre > 0:
        return nombre
    return None






def compare(proposition_player, proposition_ai,real_value):
    ecart_player = abs(proposition_player - real_value)
    ecart_ai = abs(proposition_ai - real_value)
    if ecart_player < ecart_ai:
        return "player"
    elif ecart_player > ecart_ai:
        return "ai"
    else:
        return "draw"




def play_game(modele, test, nb_rounds=5):
    voitures= test.sample(nb_rounds)
    score_player = 0
    score_ai = 0

    erreurs_player = []
    erreurs_ai = []

    for _, voiture in voitures.iterrows():
        print("Voiture :", voiture["name"])
        print("Poids :", voiture["weight"])
        proposition = None


        while proposition is None:
            texte = input("Votre estimation : ")
            proposition = read_propositions(texte)

        prediction_ai = modele.predict(pd.DataFrame([voiture[VARIABLES]]))[0]
        real_value = voiture["conso_l100km"]


        ecart_player = abs(proposition - real_value)
        ecart_ai = abs(prediction_ai - real_value)


        resultat = compare(proposition, prediction_ai, real_value)
        if resultat == "player":
           score_player += 1
        elif resultat == "ai":
           score_ai += 1

        erreurs_player.append(ecart_player)
        erreurs_ai.append(ecart_ai)
        print("Votre proposition :", proposition)
        print("Prédiction de l'IA :", prediction_ai)
        print("Consommation réelle :", real_value)
        print("Gagnant de la manche :", resultat)


        print("Score joueur :", score_player)
        print("Score IA :", score_ai)

    print("Erreur moyenne du joueur :", sum(erreurs_player) / len(erreurs_player))
    print("Erreur moyenne de l'IA :", sum(erreurs_ai) / len(erreurs_ai))


if __name__ == "__main__": 
    modele, test = train_ai() 
    play_game(modele, test)
    




