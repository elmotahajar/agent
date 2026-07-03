import json
import random 

with open("base_connaissances.json", "r", encoding="utf-8") as fichier:donnees = json.load(fichier)

def normaliser_message(m):
   return m.lower()

def detecter_intention(m, donnees):
    for intention in donnees["intentions"]:
        for mot_cle in intention["mots_cles"]:
            if mot_cle in m:
                return intention
    return None

def choisir_reponse(intention):
    if intention is None:
        return "Je n'ai pas compris, peux-tu reformuler ?"

    return random.choice(intention["reponses"])