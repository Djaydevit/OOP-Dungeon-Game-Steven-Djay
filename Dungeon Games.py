from abc import ABC, abstractmethod
import random
import sys

# ================== BASE CLASS ==================
class Character(ABC):
    def __init__(self, name, hp, attack):
        self._name = name
        self._max_hp = hp
        self._hp = hp
        self._attack = attack

    @abstractmethod
    def attack_target(self, target):
        pass

    def take_damage(self, dmg):
        self._hp -= dmg
        if self._hp < 0:
            self._hp = 0

    def is_alive(self):
        return self._hp > 0

    def get_hp(self):
        return self._hp

    def get_max_hp(self):
        return self._max_hp


# ================== PLAYER ==================
class Player(Character):
    def __init__(self, name, hp, attack, skill_power):
        super().__init__(name, hp, attack)
        self.level = 1
        self.exp = 0
        self.exp_to_level = 50

        self.x = 0
        self.y = 0

        self.heal_cooldown = 0
        self.skill_cooldown = 0

        self.skill_power = skill_power

        self.gold = 50
        self.inventory = {"heal_potion": 2, "mana_potion": 1}

    def attack_target(self, target):
        dmg = self._attack + random.randint(1, 5)
        print(f"⚔️ {self._name} menyerang ({dmg})")
        target.take_damage(dmg)

    def skill(self, target):
        if self.skill_cooldown > 0:
            print(f"⏳ Skill cooldown {self.skill_cooldown} turn!")
            return

        dmg = self.skill_power
        print(f"🔥 Skill digunakan! ({dmg})")
        target.take_damage(dmg)
        self.skill_cooldown = 2

    def heal(self):
        if self.heal_cooldown > 0:
            print(f"⏳ Cooldown {self.heal_cooldown} turn!")
            return
        if self._hp == self._max_hp:
            print("⚠️ HP penuh!")
            return

        heal = 20
        self._hp = min(self._hp + heal, self._max_hp)
        self.heal_cooldown = 2
        print(f"💚 Heal +{heal} (HP: {self._hp})")

    def use_heal_potion(self):
        if self.inventory["heal_potion"] <= 0:
            print("❌ Tidak punya potion!")
            return
        if self._hp == self._max_hp:
            print("⚠️ HP penuh!")
            return

        heal = 30
        self._hp = min(self._hp + heal, self._max_hp)
        self.inventory["heal_potion"] -= 1
        print(f"🧪 Heal Potion +{heal} HP")

    def use_mana_potion(self):
        if self.inventory["mana_potion"] <= 0:
            print("❌ Tidak punya mana potion!")
            return

        self.skill_cooldown = 0
        self.inventory["mana_potion"] -= 1
        print("🔮 Mana Potion digunakan! Skill cooldown reset!")

    def reduce_cooldown(self):
        if self.heal_cooldown > 0:
            self.heal_cooldown -= 1
        if self.skill_cooldown > 0:
            self.skill_cooldown -= 1

    def gain_exp(self, amount):
        self.exp += amount
        print(f"✨ EXP +{amount}")

        if self.exp >= self.exp_to_level:
            self.level_up()

    def level_up(self):
        self.level += 1
        self.exp = 0
        self.exp_to_level += 20

        self._max_hp += 20
        self._attack += 3
        self.skill_power += 5
        self._hp = self._max_hp

        print(f"🎉 LEVEL UP! Sekarang level {self.level}")

    def show_status(self):
        print(f"❤️ HP: {self._hp}/{self._max_hp}")
        print(f"⭐ Level: {self.level} | EXP: {self.exp}/{self.exp_to_level}")
        print(f"💰 Gold: {self.gold}")
        print(f"🧪 Heal Potion: {self.inventory['heal_potion']}")
        print(f"🔮 Mana Potion: {self.inventory['mana_potion']}")
        print(f"⏳ Heal CD: {self.heal_cooldown} | Skill CD: {self.skill_cooldown}")


# ================== ENEMY ==================
class Enemy(Character):
    def __init__(self, name, hp, attack):
        super().__init__(name, hp, attack)

    def attack_target(self, target):
        dmg = self._attack + random.randint(0, 3)
        print(f"👹 {self._name} menyerang ({dmg})")
        target.take_damage(dmg)


def random_enemy():
    enemies = [
        ("Goblin", 50, 10),
        ("Orc", 80, 12),
        ("Slime", 40, 8),
    ]
    name, hp, atk = random.choice(enemies)
    return Enemy(name, hp, atk)


# ================== DUNGEON ==================
class Dungeon:
    def __init__(self, size=5):
        self.size = size

    def display(self, player):
        for i in range(self.size):
            for j in range(self.size):
                if i == player.x and j == player.y:
                    print("🔴", end=" ")
                else:
                    print("⬜", end=" ")
            print()

    def move_player(self, player, direction):
        if direction == "w" and player.x > 0:
            player.x -= 1
        elif direction == "s" and player.x < self.size - 1:
            player.x += 1
        elif direction == "a" and player.y > 0:
            player.y -= 1
        elif direction == "d" and player.y < self.size - 1:
            player.y += 1
        else:
            print("❌ Tidak bisa ke sana!")

# ================== GAME ==================
class Game:
    def __init__(self):
        self.player = None
        self.dungeon = Dungeon()

    def home(self):
        while True:
            print("\n" + "="*30)
            print("🏠 HOME MENU")
            print("="*30)
            print("1. Start Game")
            print("2. Exit")

            choice = input(">> ")

            if choice == "1":
                self.choose_class()
                self.start()
            elif choice == "2":
                print("👋 Keluar game...")
                sys.exit()
            else:
                print("❌ Input salah!")

    def choose_class(self):
        print("\n🎭 Pilih Karakter:")
        print("1. Assassin 2. Archer 3. Fighter 4. Mage")

        choice = input(">> ")

        if choice == "1":
            self.player = Player("Assassin", 70, 20, 35)
        elif choice == "3":
            self.player = Player("Fighter", 120, 12, 20)
        elif choice == "4":
            self.player = Player("Mage", 80, 10, 40)
        else:
            self.player = Player("Archer", 90, 15, 25)

    def shop(self):
        print("\n🏪 SHOP")
        self.player.show_status()
        print("1. Heal Potion (20)")
        print("2. Mana Potion (30)")
        print("0. Keluar")

        choice = input(">> ")

        if choice == "1" and self.player.gold >= 20:
            self.player.gold -= 20
            self.player.inventory["heal_potion"] += 1
        elif choice == "2" and self.player.gold >= 30:
            self.player.gold -= 30
            self.player.inventory["mana_potion"] += 1
        elif choice == "0":
            return
        else:
            print("❌ Tidak cukup gold / input salah")

    def battle(self):
        enemy = random_enemy()
        print(f"\n⚠️ Musuh muncul: {enemy._name}!")

        while self.player.is_alive() and enemy.is_alive():
            print(f"\nHP Kamu: {self.player.get_hp()} | Musuh: {enemy.get_hp()}")
            print("1.Attack 2.Skill 3.Heal 4.Potion 5.Mana")

            c = input(">> ")

            if c == "1":
                self.player.attack_target(enemy)
            elif c == "2":
                self.player.skill(enemy)
            elif c == "3":
                self.player.heal()
            elif c == "4":
                self.player.use_heal_potion()
            elif c == "5":
                self.player.use_mana_potion()
            else:
                print("❌ Input salah!")
                continue

            self.player.reduce_cooldown()

            if enemy.is_alive():
                enemy.attack_target(self.player)

        if self.player.is_alive():
            gold = random.randint(10, 30)
            exp = random.randint(20, 40)

            self.player.gold += gold
            self.player.gain_exp(exp)

            print(f"🏆 Menang! +{gold} gold")
        else:
            print("💀 Kamu kalah...")

    def start(self):
        print("\n🔥 MASUK DUNGEON 🔥")

        while self.player.is_alive():
            self.dungeon.display(self.player)

            move = input("W/A/S/D | Q: ").lower()

            if move == "q":
                return

            self.dungeon.move_player(self.player, move)

            event = random.randint(1, 100)

            if event <= 50:
                self.battle()
            elif event <= 70:
                self.shop()

        print("💀 Mati... kembali ke menu")


# ================== RUN ==================
if __name__ == "__main__":
    Game().home()