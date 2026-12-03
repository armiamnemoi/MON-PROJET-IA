import pandas as pd 
from sklearn.linear_model import LinearRegression 
from sklearn.model_selection import train_test_split 
  
VARIABLES = ["weight", "horsepower", "cylinders"] 
TARGET = "conso_l100km"
X_train =0
X_test =0
y_train =0 
y_test =0
def train_ai(path="voitures.csv"):
    cars = pd.read_csv(path)
    VARIABLES = ["weight", "horsepower", "cylinders"] 
    TARGET = "conso_l100km"
    x = cars[VARIABLES] 
    y = cars[TARGET]
    modele3 = LinearRegression()  
    X_train, X_test, y_train, y_test = train_test_split( 
    x, y, test_size=0.2, random_state=42) 
    modele3.fit(X_train, y_train)

    print(dict(zip(VARIABLES, modele3.coef_)))

    test = cars.loc[X_test.index]
    return modele3, test

modele, test = train_ai()
print(modele)
print(len(test))
print(test.head())

def read_propositions(text):
    text = text.replace(",", ".")

    try:
        nombre = float(text)
        if nombre > 0:
            return nombre
        else:
            return None

    except ValueError:
        return None

def read_propositions(text):
    texte_corrige = text.replace(",", ".")
    try:
        nombre = float(texte_corrige)
    except ValueError:
        return None
    if nombre > 0:
        return nombre
    return None

print(read_propositions("8,5"))
print(read_propositions("abc"))
print(read_propositions("-3"))

def compare(proposition_player, proposition_ai, real_value):
    ecart_player = abs(proposition_player - real_value)
    ecart_ai = abs(proposition_ai - real_value)

    if ecart_player < ecart_ai:
        return "player"
    elif ecart_player > ecart_ai:
        return "ai"
    else:
        return "egalite"

print(compare(10, 12, 11.5))


def play_game(modele, test, nb_rounds=5):

    cars= test.sample(nb_rounds)
    
    score_player = 0
    score_ai = 0

    erreurs_player = []
    erreurs_ai = []

    for _, car in test.iterrows():

        print("Voiture :", car["name"])
        print("Poids :", car["weight"])
        print("Chevaux :", car["horsepower"])
        print("Cylindres :", car["cylinders"])

        proposition = None

        while proposition is None:
            texte = input("Votre estimation : ")
            proposition = read_propositions(texte)

        prediction_ai = modele.predict(pd.DataFrame([car[VARIABLES]]))[0]
        real_value = car["conso_l100km"]
        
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
        
        print("Erreur moyenne du joueur :",
            sum(erreurs_player) / len(erreurs_player))
        
        print("Erreur moyenne de l'IA :",
            sum(erreurs_ai) / len(erreurs_ai))
        
        
if __name__ == "__main__": 
    modele, test = train_ai() 
    play_game(modele, test) 

        