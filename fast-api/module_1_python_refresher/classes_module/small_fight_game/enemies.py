"""
Classes for simple battle game
"""

from random import random

# Parent enemy class
class Enemy:
    def __init__(self, type_of_enemy: str, health_points: int, attack_damage: int, attack_chance: float):
        self.__type_of_enemy = type_of_enemy
        self.health_points = health_points
        self.attack_damage = attack_damage
        self.attack_chance = attack_chance

    # Getters
    def get_type_of_enemy(self) -> str:
        return self.__type_of_enemy

    # Methods
    def walk_forward(self):
        print(f'{self.__type_of_enemy} moves closer towards the center of the battlefield.')

    def attack(self):
        print(f'{self.__type_of_enemy} attacks for {self.attack_damage} damage.')

    def attack_miss(self):
            print(f'{self.__type_of_enemy} missed their attack.')

    def talk(self):
        print(f'{self.__type_of_enemy} speaks.')

    def special_attack(self):
        print(f'{self.__type_of_enemy} has no special attack.')

    def round_concluded(self):
        pass


    
# Zombie class
class Zombie(Enemy):
    def __init__(self):
        super().__init__('Zombie', 10, 1, 0.5)
        self.__max_health_points = self.health_points
        self.regen_amount = 3

    def talk(self):
        print('The Zombie says "Graaaahhhhh! I want brains."')

    def spread_disease(self):
        print('The zombie is trying to spread infection.')

    def special_attack(self):
        did_special_attack_work = random() < 0.5
        available_regen = (self.__max_health_points - self.health_points) - self.regen_amount

        if did_special_attack_work and available_regen > 0:
            if available_regen < self.regen_amount:
                self.health_points += available_regen
                print(f'Zombie regenerated {available_regen} HP!')
            else:
                self.health_points += self.regen_amount
                print(f'Zombie regenerated {self.regen_amount} HP!')
            print(f'Zombie regenerated {available_regen} HP!')
        elif not did_special_attack_work:
            print('Zombie special attack failed.')
        else:
            print('Zombie HP is already full.')



# Ogre class
class Ogre(Enemy):
    def __init__(self):
        super().__init__('Ogre', 10, 3, 0.3)
        self.base_attack_damage = self.attack_damage
        self.attack_damage_boost = 4

    def talk(self):
        print('The Ogre thrashes his fists and grunts loudly.')

    def special_attack(self):
        did_special_attack_work = random() < 0.2
        
        if did_special_attack_work:
            self.attack_damage += self.attack_damage_boost
            print(f'Ogre attack has increased by {self.attack_damage_boost}!')
        else: 
            print('Ogre special attack failed.')

    def round_concluded(self):
        self.attack_damage = self.base_attack_damage

