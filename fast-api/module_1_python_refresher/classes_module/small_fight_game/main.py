from enemies import *

def print_enemy_stats(enemy: Enemy):
    print(f'{enemy.get_type_of_enemy()} has {enemy.get_health_points()} health points and can do an attack of {enemy.get_attack_damage()} damage.')

zombie = Zombie()
ogre = Ogre()

print_enemy_stats(zombie)
print_enemy_stats(ogre)
print()

zombie.walk_forward()
zombie.talk()
zombie.attack()
zombie.spread_disease()
print()

ogre.walk_forward()
ogre.talk()
ogre.attack()

