import random
from save import save_game, load_game

PV_MAX = 100

def create_player(name: str) -> dict:
    return {"nom": name, "PV": PV_MAX, "inventaire": []}

def attaquer(player: dict):
    player["PV"] -= 10
    if player["PV"] <= 0:
        player["PV"] = 0
        print(f"{player['nom']} a perdu 10 PV. PV restants : {player['PV']}")
        print(f"{player['nom']} est mort . Fin de la partie.")
        exit()
    else:
        print(f"{player['nom']} a perdu 10 PV. PV restants : {player['PV']}")

def fouiller(player: dict):
    objets = ["épée", "potion", "bouclier", "clé magique"]
    objet = random.choice(objets)
    player["inventaire"].append(objet)
    print(f"{player['nom']} a trouvé {objet}")

def se_reposer(player: dict):
    if player["PV"] < PV_MAX:
        gain = 5
        avant = player["PV"]
        player["PV"] = min(PV_MAX, player["PV"] + gain)
        print(f"{player['nom']} se repose (+{player['PV'] - avant} PV). PV : {player['PV']}")
    else:
        print(f"{player['nom']} est déjà au maximum ({PV_MAX} PV).")

try:
    player = load_game("save.json")
    print("Partie chargée:", player)
except FileNotFoundError:
    player = create_player("Othman")
    print("Nouvelle partie créée:", player)

while True:
    action = input("Action (attaquer/fouiller/reposer/sauver/quitter) : ").strip().lower()
    if action == "attaquer":
        attaquer(player)
    elif action == "fouiller":
        fouiller(player)
    elif action == "reposer":
        se_reposer(player)
    elif action == "sauver":
        save_game(player, "save.json")
        print("Partie sauvegardée.")
    elif action == "quitter":
        print("Fin du jeu.")
        break
    else:
        print("Action inconnue.")
