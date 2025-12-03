class Player:
    def __init__(self, name):
        self.name = name
        self.hp = 100

    def cast_spell(self, spell, target):
        if spell == "fire":
            damage = 20
            print(f"{self.name} использует Огненное заклинание! 🔥 -{damage} HP")
            target.hp -= damage

        elif spell == "ice":
            damage = 15
            print(f"{self.name} использует Ледяное заклинание! ❄️ -{damage} HP")
            target.hp -= damage

        elif spell == "heal":
            heal = 25
            self.hp += heal
            print(f"{self.name} использует Лечение! ❤️ +{heal} HP")

        else:
            print("Неизвестное заклинание!")
    

class Monster:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def attack(self, target):
        damage = 10
        print(f"{self.name} атакует! 🗡️ -{damage} HP")
        target.hp -= damage


def main():
    player = Player("Маг")
    monster = Monster("Гоблин", 50)

    while player.hp > 0 and monster.hp > 0:
        print(f"\nВаши HP: {player.hp} | HP монстра: {monster.hp}")
        print("Выберите заклинание: fire, ice, heal")

        spell = input(">>> ").lower()
        player.cast_spell(spell, monster)

        if monster.hp <= 0:
            print("Вы победили монстра! 🏆")
            break

        monster.attack(player)

        if player.hp <= 0:
            print("Вы проиграли... 😢")


if __name__ == "__main__":
    main()