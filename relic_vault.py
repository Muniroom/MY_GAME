import random
import os

VAULT_FILE = "royal_vault.txt"

def load_vault():
    if not os.path.exists(VAULT_FILE):
        reset_vault()
    with open(VAULT_FILE, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def save_vault(relics):
    with open(VAULT_FILE, "w", encoding="utf-8") as f:
        for relic in relics:
            f.write(relic + "\n")

def reset_vault():
    relics = [
        "Корона Мудрости",
        "Щит Верности",
        "Меч Справедливости",
        "Кольцо Принцессы Луны",
        "Плащ Невидимости"
    ]
    save_vault(relics)

def generate_new_relics():
    prefixes = ["Золотой", "Серебряный", "Огненный", "Ледяной", "Священный"]
    items = ["Меч", "Щит", "Корона", "Кольцо", "Плащ", "Посох", "Амулет"]
    new = [f"{random.choice(prefixes)} {random.choice(items)}" for _ in range(5)]
    save_vault(new)
    print("✨ Королевская сокровищница пополнена новыми реликвиями!")