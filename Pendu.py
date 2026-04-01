import random

mots = ["amour", "basket", "courir", "addidas", "portable","music"]
mot_a_deviner = random.choice(mots)
lettres_trouvees = []
tentatives = 6

print("=== Jeu du Pendu ===")

while tentatives > 0:
    mot_affiche = ""
    for lettre in mot_a_deviner:
        if lettre in lettres_trouvees:
            mot_affiche += lettre
        else:
            mot_affiche += "_"
            
    print(f"\nMot mystère : {mot_affiche}")

    if "_" not in mot_affiche:
        print("\nFélicitations, vous avez gagné ! Le mot était bien :", mot_a_deviner)
        break
        
    print(f"Tentatives restantes : {tentatives}")
    essai = input("Proposez une lettre : ").lower()
    
    if len(essai) != 1 or not essai.isalpha():
        print("Veuillez entrer une seule lettre valide.")
        continue
        
    if essai in lettres_trouvees:
        print("Vous avez déjà essayé cette lettre.")
    elif essai in mot_a_deviner:
        print("Bonne lettre !")
        lettres_trouvees.append(essai)
    else:
        print("Mauvaise lettre...")
        lettres_trouvees.append(essai)
        tentatives -= 1

if tentatives == 0:
    print(f"\nVous avez perdu ! Le mot qu'il fallait trouver était : {mot_a_deviner}")