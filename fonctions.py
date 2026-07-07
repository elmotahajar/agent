import json
import random
import string
import unicodedata
import difflib

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

with open("base_connaissances.json", "r", encoding="utf-8") as fichier:
    donnees = json.load(fichier)


def normaliser_message(m):
    m = m.lower()
    m = unicodedata.normalize('NFD', m)
    m = ''.join(c for c in m if unicodedata.category(c) != 'Mn')
    m = m.replace('-', ' ')
    m = m.translate(str.maketrans('', '', string.punctuation))
    m = m.strip()
    mots = m.split()
    return mots


def mots_similaires(mot1, mot2, seuil=0.8):
    ratio = difflib.SequenceMatcher(None, mot1, mot2).ratio()
    return ratio >= seuil


def detecter_intention(m, donnees):
    """Prototype 2 : détection par règles + similarité de mots (difflib)."""
    meilleure_intention = None
    meilleur_score = 0
    for intention in donnees["intentions"]:
        score = 0
        for mot_cle in intention["mots_cles"]:
            mots_cle_liste = mot_cle.split()
            n = len(mots_cle_liste)
            for i in range(len(m) - n + 1):
                fenetre = m[i:i+n]
                if all(mots_similaires(fenetre[j], mots_cle_liste[j]) for j in range(n)):
                    score += 1
        if score > meilleur_score:
            meilleur_score = score
            meilleure_intention = intention
    return meilleure_intention


def choisir_reponse(intention):
    if intention is None:
        return "Je n'ai pas compris, peux-tu reformuler ?"
    return random.choice(intention["reponses"])




def entrainer_modele(chemin_dataset="donnees_entrainement.json"):
    
    with open(chemin_dataset, "r", encoding="utf-8") as f:
        exemples = json.load(f)["donnees_entrainement"]

    phrases = [ex["texte"] for ex in exemples]
    intentions = [ex["intention"] for ex in exemples]

    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(phrases)

    modele = MultinomialNB()
    modele.fit(X, intentions)

    return vectorizer, modele


def predire_intention_ml(message_brut, vectorizer, modele):
   
    vecteur = vectorizer.transform([message_brut])
    return modele.predict(vecteur)[0]


if __name__ == "__main__":

    vectorizer, modele = entrainer_modele()

    for phrase_test in ["coucou tout le monde", "c'est gentil de ta part", "je dois y aller"]:
        intention_predite = predire_intention_ml(phrase_test, vectorizer, modele)
        print(f"Phrase : \"{phrase_test}\" -> intention prédite : {intention_predite}")