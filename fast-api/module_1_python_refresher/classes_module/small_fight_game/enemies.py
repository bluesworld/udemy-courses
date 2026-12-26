class Enemy:
    def __init__(self, type_of_enemy: str, health_points: int, attack_damage: int):
        self.__type_of_enemy = type_of_enemy
        self.__health_points = health_points
        self.__attack_damage = attack_damage

    # Getters
    def get_type_of_enemy(self) -> str:
        return self.__type_of_enemy

    def get_attack_damage(self) -> int:
        return self.__attack_damage

    def get_health_points(self) -> int:
        return self.__health_points

    # Methods
    def walk_forward(self):
        print(f'{self.__type_of_enemy} moves closer to you.')

    def attack(self):
        print(f'{self.__type_of_enemy} attacks for {self.__attack_damage} damage.')

    def talk(self):
        print(f'{self.__type_of_enemy} speaks.')
    

class Zombie(Enemy):
    def __init__(self):
        super().__init__('Zombie', 10, 1)

    def talk(self):
        print('Zombie says: Graaaahhhhh. I want brains.')

    def spread_disease(self):
        print('The zombie is trying to spread infection.')

class Ogre(Enemy):
    def __init__(self):
        super().__init__('Ogre', 20, 4)

    

