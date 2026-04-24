#4-m
class GameCharacter:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self,damage):
        self.damage = damage
        print(f"{self.name} zaraz oldi: {self.damage}HP qoldi")

    def heal(self,hael):
        self.hael =hael
        print(f"Tiklandi: {self.health}Hp")

u1 = GameCharacter("Ali", 90)
u1.attack(70)
u1.heal(1)
