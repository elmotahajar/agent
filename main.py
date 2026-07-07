from fonctions import *

# Entraîner le modèle une seule fois, au démarrage
vectorizer, modele = entrainer_modele()


def trouver_intention_par_nom(nom_intention, donnees):
    for intention in donnees["intentions"]:
        if intention["intention"] == nom_intention:
            return intention
    return None


print("Bonjour ! Je suis votre agent. Tapez 'quitter' pour terminer.")

while True:
    message = input("Vous : ")

    if message.strip().lower() == "quitter":
        print("Au revoir !")
        break

    nom_intention_predite = predire_intention_ml(message, vectorizer, modele)
    intention = trouver_intention_par_nom(nom_intention_predite, donnees)
    reponse = choisir_reponse(intention)

    print("Agent :", reponse)