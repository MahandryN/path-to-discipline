# main.py - Le cœur de Path to Discipline

import json
import datetime

# Initialisation de tes stats (format simple)
stats = {
    "Cognition": 0,
    "Physique": 0,
    "Rigueur": 0,
    "Assets": 0
}

def log_action(category, points):
    if category in stats:
        stats[category] += points
        print(f"Action enregistrée : +{points} XP en {category}")
    else:
        print("Catégorie invalide.")

# Exemple d'utilisation
log_action("Cognition", 10)
print(f"Stats actuelles : {stats}")
