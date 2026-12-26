"""
Hero for simple battle game
"""

class Weapon:
    def __init__(self, weapon_type: str, attack_damage_boost: int, attack_chance_boost):
        self.__weapon_type = weapon_type
        self.attack_damage_boost = attack_damage_boost
        self.attack_chance_boost = attack_chance_boost

    def get_weapon_type(self) -> str:
        return self.__weapon_type

class Hero:
    def __init__(self, name: str, health_points: int, attack_damage: int, attack_chance: float, weapon: Weapon | None = None):
        self.name = name
        self.health_points = health_points
        self.attack_damage = attack_damage
        self.attack_chance = attack_chance
        self.is_weapon_equipped = False
        self.weapon = weapon

    def equip_weapon(self):
        if self.weapon is not None and not self.is_weapon_equipped:
            self.attack_damage += self.weapon.attack_damage_boost
            self.attack_chance += self.weapon.attack_chance_boost
            self.is_weapon_equipped = True

    def attack(self):
        print(f'{self.name} attacks for {self.attack_damage} damage.')
    
    def attack_miss(self):
        print(f'{self.name} missed their attack.')

    def talk(self):
        print(f'{self.name} shouts: "For glory!".')

    def walk_forward(self):
            print(f'{self.name} moves closer towards the center of the battlefield.')