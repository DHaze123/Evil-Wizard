import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
        self.shielded = False
        self.evading = False

    # Randomized attack damage
    def attack(self, opponent):
        damage = random.randint(self.attack_power - 5, self.attack_power + 5)

        # Check if opponent is evading
        if opponent.evading:
            print(f"{opponent.name} evaded the attack!")
            opponent.evading = False
            return

        # Check if opponent is shielded
        if opponent.shielded:
            print(f"{opponent.name}'s shield blocked the attack!")
            opponent.shielded = False
            return

        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")

        if opponent.health <= 0:
            opponent.health = 0
            print(f"{opponent.name} has been defeated!")

    # Healing method
    def heal(self):
        heal_amount = random.randint(15, 30)
        self.health += heal_amount

        # Prevent health from exceeding max health
        if self.health > self.max_health:
            self.health = self.max_health

        print(f"{self.name} heals for {heal_amount} health!")
        print(f"Current Health: {self.health}/{self.max_health}")

    # Display stats
    def display_stats(self):
        print(f"\n{self.name}'s Stats")
        print(f"Health: {self.health}/{self.max_health}")
        print(f"Attack Power: {self.attack_power}")


# Warrior class
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    # Ability 1
    def power_strike(self, opponent):
        damage = self.attack_power + 20
        opponent.health -= damage
        print(f"{self.name} uses Power Strike for {damage} damage!")

    # Ability 2
    def battle_cry(self):
        self.attack_power += 5
        print(f"{self.name} uses Battle Cry! Attack power increased.")


# Mage class
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    # Ability 1
    def fireball(self, opponent):
        damage = self.attack_power + 15
        opponent.health -= damage
        print(f"{self.name} casts Fireball for {damage} damage!")

    # Ability 2
    def magic_barrier(self):
        self.shielded = True
        print(f"{self.name} casts Magic Barrier and will block the next attack!")


# Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=30)

    # Ability 1
    def quick_shot(self, opponent):
        damage = random.randint(15, 25) * 2
        opponent.health -= damage
        print(f"{self.name} uses Quick Shot for {damage} damage!")

    # Ability 2
    def evade(self):
        self.evading = True
        print(f"{self.name} prepares to evade the next attack!")


# Paladin class
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=20)

    # Ability 1
    def holy_strike(self, opponent):
        damage = self.attack_power + 25
        opponent.health -= damage
        print(f"{self.name} uses Holy Strike for {damage} damage!")

    # Ability 2
    def divine_shield(self):
        self.shielded = True
        print(f"{self.name} activates Divine Shield!")


# Evil Wizard class
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=180, attack_power=18)

    # Wizard regenerates health
    def regenerate(self):
        heal_amount = 10
        self.health += heal_amount

        if self.health > self.max_health:
            self.health = self.max_health

        print(f"{self.name} regenerates {heal_amount} health!")
        print(f"{self.name}'s Health: {self.health}/{self.max_health}")


# Character creation menu
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Paladin")

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)

    elif class_choice == '2':
        return Mage(name)

    elif class_choice == '3':
        return Archer(name)

    elif class_choice == '4':
        return Paladin(name)

    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)


# Battle system
def battle(player, wizard):

    while wizard.health > 0 and player.health > 0:

        print("\n========== YOUR TURN ==========")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        # Normal attack
        if choice == '1':
            player.attack(wizard)

        # Special abilities
        elif choice == '2':

            # Warrior abilities
            if isinstance(player, Warrior):
                print("1. Power Strike")
                print("2. Battle Cry")
                ability = input("Choose ability: ")

                if ability == '1':
                    player.power_strike(wizard)
                elif ability == '2':
                    player.battle_cry()

            # Mage abilities
            elif isinstance(player, Mage):
                print("1. Fireball")
                print("2. Magic Barrier")
                ability = input("Choose ability: ")

                if ability == '1':
                    player.fireball(wizard)
                elif ability == '2':
                    player.magic_barrier()

            # Archer abilities
            elif isinstance(player, Archer):
                print("1. Quick Shot")
                print("2. Evade")
                ability = input("Choose ability: ")

                if ability == '1':
                    player.quick_shot(wizard)
                elif ability == '2':
                    player.evade()

            # Paladin abilities
            elif isinstance(player, Paladin):
                print("1. Holy Strike")
                print("2. Divine Shield")
                ability = input("Choose ability: ")

                if ability == '1':
                    player.holy_strike(wizard)
                elif ability == '2':
                    player.divine_shield()

        # Heal action
        elif choice == '3':
            player.heal()

        # Display stats
        elif choice == '4':
            player.display_stats()
            wizard.display_stats()

        else:
            print("Invalid choice. Try again.")

        # Wizard's turn
        if wizard.health > 0:
            print("\n========== WIZARD'S TURN ==========")

            # Wizard regenerates health
            wizard.regenerate()

            # Wizard attacks player
            wizard.attack(player)

        # Check if player lost
        if player.health <= 0:
            print(f"\n{player.name} has been defeated!")
            print("GAME OVER!")
            break

    # Check if wizard lost
    if wizard.health <= 0:
        print(f"\nCongratulations! {player.name} defeated {wizard.name}!")
        print("YOU WIN!")


# Main game function
def main():
    print("=== HERO VS EVIL WIZARD ===")

    player = create_character()

    wizard = EvilWizard("The Dark Wizard")

    print(f"\nA wild {wizard.name} appears!")

    battle(player, wizard)


# Run the game
if __name__ == "__main__":
    main()