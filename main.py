from fonctions import *

print("Bonjour ! Je suis votre assistant. Tapez 'quitter' pour terminer.")

while True:
    message = input("Vous : ")

    if message.strip().lower() == "quitter":
        print("Au revoir !")
        break

    m = normaliser_message(message)
    intention = detecter_intention(m, donnees)
    reponse = choisir_reponse(intention)

    print("Agent :", reponse)