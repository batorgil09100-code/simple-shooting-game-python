class Player:

    def __init__(self, name, hp, regen, shoot):
        self.name = name
        self.hp = hp
        self.regen = regen
        self.shoot = shoot


class Shreif(Player):

    def attack(self, enemy):
        enemy.hp -= 1

    def heal(self, myself):
        myself.hp += 1

class Outlaw(Player):

    def attack(self, enemy):
        enemy.hp -= 1

    def heal(self, myself):
        myself.hp += 1

class Deputy(Player):

    def attack(self, enemy):
        enemy.hp -= 1

    def heal(self, myself):
        myself.hp += 1

class Renegade(Player):

    def attack(self, enemy):
        enemy.hp -= 1

    def heal(self, myself):
        myself.hp += 1

p1 = Shreif("bob", 5, 1, 1)
p2 = Outlaw("Ryan", 5, 1, 1)
p3 = Deputy("alex", 5, 1, 1)
p4 = Renegade("john", 5, 1, 1)


def alive_players():
    alive = 0

    if p1.hp > 0:
        alive += 1
    if p2.hp > 0:
        alive += 1
    if p3.hp > 0:
        alive += 1
    if p4.hp > 0:
        alive += 1

    return alive

turn = 1

while True:

    if turn == 1:
        print("p1 turn")
        action = input("shoot or heal: ")

        if action == "shoot":
            target = input("p2, p3 or p4: ")

            if target == "p2":
                p1.attack(p2)
            elif target == "p3":
                p1.attack(p3)
            elif target == "p4":
                p1.attack(p4)

        elif action == "heal":
            p1.heal(p1)

        turn = 2


    elif turn == 2:
        print("p2 turn")
        action = input("shoot or heal: ")

        if action == "shoot":
            target = input("p1, p3 or p4: ")

            if target == "p1":
                p2.attack(p1)
            elif target == "p3":
                p2.attack(p3)
            elif target == "p4":
                p2.attack(p4)

        elif action == "heal":
            p2.heal(p2)

        turn = 3


    elif turn == 3:
        print("p3 turn")
        action = input("shoot or heal: ")

        if action == "shoot":
            target = input("p1, p2 or p4: ")

            if target == "p1":
                p3.attack(p1)
            elif target == "p2":
                p3.attack(p2)
            elif target == "p4":
                p3.attack(p4)

        elif action == "heal":
            p3.heal(p3)

        turn = 4


    elif turn == 4:
        print("p4 turn")
        action = input("shoot or heal: ")

        if action == "shoot":
            target = input("p1, p2 or p3: ")

            if target == "p1":
                p4.attack(p1)
            elif target == "p2":
                p4.attack(p2)
            elif target == "p3":
                p4.attack(p3)

        elif action == "heal":
            p4.heal(p4)

        turn = 1


    print("HP:")
    print("p1:", p1.hp)
    print("p2:", p2.hp)
    print("p3:", p3.hp)
    print("p4:", p4.hp)


    if alive_players() == 1:
        print("Game Over!")

        if p1.hp > 0:
            print("p1 wins!")
        elif p2.hp > 0:
            print("p2 wins!")
        elif p3.hp > 0:
            print("p3 wins!")
        elif p4.hp > 0:
            print("p4 wins!")

        break