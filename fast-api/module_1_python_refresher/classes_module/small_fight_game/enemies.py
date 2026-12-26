class Enemy:
    def __init__(self, type_of_enemy: str, health_points: int, attack_damage: int):
        self.type_of_enemy = type_of_enemy
        self.health_points = health_points
        self.attack_damage = attack_damage

class Zombie(Enemy):
    def __init__(self):
        super().__init__('Zombie', 10, 1)

