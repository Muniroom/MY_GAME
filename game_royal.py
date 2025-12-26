from royal_hero import RoyalHero
from relic_vault import load_vault, save_vault, generate_new_relics
import random

class NobleKnight:
    def __init__(self, name, hp=100, power=20):
        self.name = name
        self.hp = hp
        self.power = power

    def strike(self, foe):
        damage = random.randint(self.power - 5, self.power + 5)
        foe.hp -= damage
        print(f"{self.name} наносит {damage} урона! У {foe.name} осталось {foe.hp} HP.")

def duel(hero, foe_name="Теневой Рыцарь"):
    print("\n⚔️ Дуэль начинается!")
    player_knight = NobleKnight(hero.name, hp=hero.health, power=25)
    enemy = NobleKnight(foe_name, hp=80, power=18)

    while player_knight.hp > 0 and enemy.hp > 0:
        player_knight.strike(enemy)
        if enemy.hp <= 0:
            print("👑 Вы одержали победу!")
            break
        enemy.strike(player_knight)
        if player_knight.hp <= 0:
            print("💀 Вы пали в бою за честь королевства...")
            break
    hero.health = max(0, player_knight.hp)
    return player_knight.hp > 0

def main():
    print("🏰 Добро пожаловать в «Принцессу и Рыцаря Последней Надежды»!")

    name = input("Имя рыцаря/принцессы: ").strip()
    secret = input("Королевский код (пароль): ").strip()

    auth_file = "royal_auth.txt"
    registry = {}
    try:
        with open(auth_file, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split(":", 1)
                if len(parts) == 2:
                    registry[parts[0]] = parts[1]
    except FileNotFoundError:
        pass

    if name in registry:
        if registry[name] != secret:
            print("❌ Неверный королевский код!")
            return
    else:
        with open(auth_file, "a", encoding="utf-8") as f:
            f.write(f"{name}:{secret}\n")

    hero = RoyalHero.load(name)
    if hero and hero.code == secret:
        print(f"👑 Рады видеть вас снова, {hero.name}!")
    else:
        print("✨ Создаём нового защитника королевства...")
        hero = RoyalHero(name, secret)

    # Основной игровой цикл
    while True:
        vault = load_vault()
        all_relics = set(vault)

        # Воскрешение при смерти
        if hero.health <= 0:
            print("\n💀 Вы пали... Но дух королевства не покинул вас!")
            print("Ваше здоровье восстановлено до 30. Все реликвии возвращены в сокровищницу.")
            vault = load_vault()
            vault.extend(hero.relics)
            save_vault(vault)
            hero.relics = []
            hero.health = 30

        print(f"\nТекущий квест: {hero.current_quest or 'не выбран'}")
        print("1. Замок Вечной Зари")
        print("2. Логово Дракона")
        print("3. Зачарованный Лес")
        print("4. Королевское меню")
        choice = input("Ваш выбор (1-4): ").strip()

        # === ЗАМОК ===
        if choice == "1":
            hero.current_quest = "Замок Вечной Зари"
            print("\n🏰 Вы входите в Замок Вечной Зари...")
            print("Перед вами:")
            print("A. Тронный зал (испытание чести)")
            print("B. Библиотека древних знаний")
            ch = input("Выбор (A/B): ").strip().lower()
            if ch == "a":
                print("Вас вызывает на дуэль Теневой Рыцарь!")
                if duel(hero, "Теневой Рыцарь"):
                    if vault:
                        relic = vault.pop(0)
                        hero.relics.append(relic)
                        print(f"👑 Вы получили: {relic}")
                    else:
                        print("Сокровищница пуста.")
                else:
                    print("Вы отступили, чтобы вернуться сильнее.")
            else:
                print("Библиотекарь дарит вам реликвию!")
                if vault:
                    relic = vault.pop()
                    hero.relics.append(relic)
                    print(f"📚 Вы получили: {relic}")
                else:
                    print("Книги молчат...")
            save_vault(vault)

        # === ДРАКОН ===
        elif choice == "2":
            hero.current_quest = "Логово Дракона"
            print("\n🐉 Вы приближаетесь к Логову Дракона...")
            print("Два пути:")
            print("A. Сразиться с драконом напрямую")
            print("B. Обойти его и украсть яйцо")
            ch = input("Выбор (A/B): ").strip().lower()
            if ch == "a":
                print("Дракон извергает пламя!")
                if duel(hero, "Дракон Алого Пламени"):
                    if vault:
                        relic = vault.pop(0)
                        hero.relics.append(relic)
                        print(f"🔥 Вы получили: {relic}")
                    else:
                        print("Дракон улетел без сокровищ.")
                else:
                    print("Вы чудом спаслись...")
            else:
                print("Вы украли яйцо! (+2 реликвии, -25 HP)")
                hero.health -= 25
                count = 0
                for _ in range(2):
                    if vault:
                        relic = vault.pop()
                        hero.relics.append(relic)
                        count += 1
                if count > 0:
                    print(f"🥚 Вы получили {count} реликв(ию/ий)!")
                else:
                    print("Яйцо оказалось пустым...")
            save_vault(vault)

        # === ЛЕС ===
        elif choice == "3":
            hero.current_quest = "Зачарованный Лес"
            print("\n🌳 Вы входите в Зачарованный Лес...")
            print("Перед вами:")
            print("A. Поляна фей")
            print("B. Пещера древнего тролля")
            ch = input("Выбор (A/B): ").strip().lower()
            if ch == "a":
                print("Феи даруют благословение!")
                if vault:
                    relic = vault.pop()
                    hero.relics.append(relic)
                    print(f"🧚 Вы получили: {relic}")
                else:
                    print("Феи исчезли в тумане.")
            else:
                print("Тролль атакует!")
                if duel(hero, "Древний Тролль"):
                    if vault:
                        relic = vault.pop(0)
                        hero.relics.append(relic)
                        print(f"💎 Вы получили: {relic}")
                    else:
                        print("Пещера пуста.")
                else:
                    print("Вы сбежали...")
            save_vault(vault)

        # === МЕНЮ ===
        elif choice == "4":
            if set(hero.relics) >= all_relics and len(hero.relics) == len(all_relics):
                print("\n🎉 Вы собрали все реликвии королевства!")
                generate_new_relics()
                hero.relics = []
                vault = load_vault()
                all_relics = set(vault)

            print(f"\n--- Статус ---")
            print(f"❤️ Здоровье: {hero.health}")
            print(f"👑 Ваши реликвии ({len(hero.relics)}): {', '.join(hero.relics) if hero.relics else '—'}")
            print("\nКоролевские действия:")
            print("V. Показать сокровищницу")
            print("S. Сохранить и покинуть королевство")
            print("Q. Выйти без сохранения")
            action = input("Выбор (V/S/Q): ").strip().lower()

            if action == "v":
                vault_now = load_vault()
                if vault_now:
                    print("\n👑 Королевская сокровищница:")
                    for i, relic in enumerate(vault_now, 1):
                        print(f"  {i}. {relic}")
                else:
                    print("\n👑 Сокровищница пуста. Ожидайте новых сокровищ!")

            elif action == "s":
                hero.save()
                print("✅ Ваш путь сохранён. Да хранит вас королевство!")
                break

            elif action == "q":
                vault_now = load_vault()
                vault_now.extend(hero.relics)
                save_vault(vault_now)
                print("❌ Все реликвии возвращены в сокровищницу.")
                break

            else:
                print("Неизвестный приказ.")

        else:
            print("Такой команды нет. Выберите 1–4.")

if __name__ == "__main__":
    main()