from enemies import *
from random import random, randint

def print_enemy_stats(enemy: Enemy):
    print(f'{enemy.get_type_of_enemy()} has {enemy.health_points} health points and can do an attack of {enemy.attack_damage} damage.')

def battle(e1: Enemy, e2: Enemy):
    e1_type = e1.get_type_of_enemy()
    e2_type = e2.get_type_of_enemy()

    e1.walk_forward()
    e1.talk()
    e2.walk_forward()
    e2.talk()
    print(f'Begin battle: {e1_type} vs {e2_type}')
    print('FIGHT!\n')

    while e1.health_points > 0 and e2.health_points > 0:


        def attack(attacker: Enemy, attacked: Enemy):
            did_attack_hit = random() <= attacker.attack_chance
            if did_attack_hit:
                attacker.attack()
                attacked.health_points -= attacker.attack_damage
            else:
                attacker.attack_miss()
            print(f'{attacked.get_type_of_enemy()} has {attacked.health_points} HP left.')

        e1.special_attack()
        e2.special_attack()
    
        if (randint(1,2) == 1):
            attack(e1, e2)
            attack(e2, e1)
        else:
            attack(e2, e1)
            attack(e1, e2)
        
        e1.round_concluded()
        e2.round_concluded()
        print()
    else:
        print()

    if e1.health_points > 0:
        print(f'{e1_type} wins!')
    else:
       print(f'{e2_type} wins!') 

zombie = Zombie()
ogre = Ogre()

battle(zombie, ogre)