class Enemy:
    def __init__(self, type_of_enemy: str, health_points: int, attack_damage: int):
        self.type_of_enemy = type_of_enemy
        self.health_points = health_points
        self.attack_damage = attack_damage

    def walk_forward(self):
        print(f'{self.type_of_enemy} moves closer to you')

    def attack(self):
        print(f'{self.type_of_enemy} attacks for {self.attack_damage} damage')
    

class Zombie(Enemy):
    def __init__(self):
        super().__init__('Zombie', 10, 1)

    def talk(self):
        print('Zombie says: Graaaahhhhh. I want brains.')

    

