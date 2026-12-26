from enemies import *
from hero import *
from random import random, randint

def print_enemy_stats(enemy: Enemy):
    print(f'{enemy.get_type_of_enemy()} has {enemy.health_points} health points and can do an attack of {enemy.attack_damage} damage.')


def attack(attacker: Hero | Enemy, attacked: Hero | Enemy):
    did_attack_hit = random() <= attacker.attack_chance
    if did_attack_hit:
        attacker.attack()
        attacked.health_points -= attacker.attack_damage
    else:
        attacker.attack_miss()
    print(f'{attacked.name if type(attacked) == Hero else attacked.get_type_of_enemy()} has {attacked.health_points} HP left.')


def battle(hero: Hero, enemy: Enemy):
    enemy_type = enemy.get_type_of_enemy()

    hero.walk_forward()
    enemy.talk()
    hero.walk_forward()
    enemy.talk()
    print(f'Begin battle: {hero.name} vs {enemy_type}')
    print('FIGHT!\n')

    while hero.health_points > 0 and enemy.health_points > 0:
        enemy.special_attack()
    
        if (randint(1,2) == 1):
            first, second = hero, enemy
        else:
            first, second = enemy, hero
        
        attack(first, second)
        if second.health_points <= 0:
            print()
            break
        attack(second, first)
        
        enemy.round_concluded()
        print()

    if hero.health_points > 0:
        print(f'{hero.name} wins!')
    else:
       print(f'{enemy_type} wins!') 

zombie = Zombie()
ogre = Ogre()
enemy = zombie if randint(0, 1) else ogre

blue = Hero(name='Blue', health_points=10, attack_damage=1, attack_chance=0.3)
holy_sword = Weapon(weapon_type='Holy Sword', attack_damage_boost=5 , attack_chance_boost=0.2)
blue.weapon = holy_sword
blue.equip_weapon()

battle(blue, enemy)