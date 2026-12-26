from enemies import *

def print_enemy_stats(enemy: Enemy):
    print(f'{enemy.type_of_enemy} has {enemy.health_points} health points and can do an attack of {enemy.attack_damage} damage.')

zombie = Zombie()

print_enemy_stats(zombie)
print()

zombie.walk_forward()
zombie.talk()
zombie.attack()
