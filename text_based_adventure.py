#Santiago Pineda, Text based adventure
# File "p:\SP-CP1Projects\SP-CP1Projects-13\grand_magasin_sisyphe.py", line 4
    #print("Hello world"
        # ^
#LogicError: Did you really think you could do that?
import random
import time
level = 0
eyeballs = 0
eyeballs_spent = 0
preservation = 0
pulsation = 0
enemy_perservation = 0
enemy_pulsation = 0
tremor = 0
bleed = 0
enemy_tremor = 0
enemy_bleed = 0
pattern_change = 0
rank = ""
items = []
weapons_list_owned = []
weapon_list = ["Gaunlet", "Noir handbag", "Noir cane", "Noir shoe", "Hammer of the Le Noir Brand manager", "Umbrella of the B3F manager", "Cage of infinite replays", "Scissors of the Alterationist", "Star wand of the King of Needleworks", "Maw of Blackthread", "Colorful thread of Putty", "Knife of the Sous Chef", "Le Rouge Nail", 'Duel Distored nails of Le Rouge', "Le Rouge Sickle", "Whip of Buffet"]
gms_map = {
    "FLoor one" : {
        "Casualwear hall":"Player start",
        "Beauty hall":"decision point of where the adventure goes",
        "Le Noir Contemporary Hall": "where the user can join Le Noir",
        "Le Rouge Contemporary Hall":  "Where the user can join Le Rouge"
    },
    "Floor two" : {
        "Elevator Room": "Start of the floor",
        "Luxury hall": "Final area for Le Noir",
        "The Luxury Hall Cradle": "Final boss for Le Noir",
    },
    "FLoor Three" : {
        "Corridor": "where the user can travel around to all locations",
        "Alteration Shop" : "Mostly where the Le Rouge path starts as everything after is different",
        "Boutique De Rouge": "area owned by Le Rouge",
        "Maison De Noir": "area owned by Le Noir",
        "Public address room":"Where the floor manager is, boss fight for Le Rouge",
    },
    "Floor Four" : {
        "Corridor": "where the user can travel around to all locations on this floor",
        "Footwear hall": "An area owned by Le Noir, dedicated to footwear",
        "Furniture hall": "where mannequins based on furniture are",
        "Le Noir handbag hall": "where handbags are made by the Noir",
        "Le Rouge Handbag Hall": "Where handbags are made by the Rouge",
        "Lost Child Center": "Secret area found in the Le Rouge path, and Le Kaki path"
    },
    "Floor Five" : {
        "Staircase": "Where the player starts in",
        "Dining Room": "Final Boss of Le Rouge "
    },
    "Sixth Floor" : {
        "Reception room": "Final boss for Le Kaki"
    },
    "Basement Floor One": {
        "Fresh meat section": "where meat is produced, where the player starts in on this floor",
        "Corridor" : "leads to the rest of the rooms",
        "Food Court": "where a boss is located, and food is bought",
        "Elevator Hall" : "Where the elevator is found "
    },
    "Basement Floor Two": {
        "Spinning mill: Where the player starts"
        "Dyehouse: where dyes are given"
        "Dye tear storage: some fights to get the dye you need"
        "Corridor: leads to the areas after the spinning mill"
        "Skein nest: where the floor manager is in"
    },
    "Basement Floor Three" : {


    },
}


def special_abilities(weapon):
    global item_attack
    global item_defense
    global special_ability
    if weapon == "Gaunlet":
        item_attack = 3
        item_defense = 4
        special_ability = "Un, Deux"
    elif weapon == "Noir handbag":
        item_attack = 5
        item_defense = 7
        special_ability = "Le Noir: Fabric"
        return item_attack, item_defense, special_ability
    elif weapon == "Noir cane":
        item_attack = 6
        item_defense = 8
        special_ability = "Ushering Custommer"
        return item_attack, item_defense, special_ability
    elif weapon == "Noir shoe":
        item_attack = 10
        item_defense = 7
        special_ability = "Feedback"
        return item_attack, item_defense, special_ability
    elif weapon == "Hammer of the Le Noir Brand manager":
        item_attack = 34
        item_defense = 40
        special_ability = "The Lord's Will and Values Be With Us"
        return item_attack, item_defense, special_ability
    elif weapon == "Umbrella of the B3F manager":
        item_attack = 33
        item_defense = 27
        special_ability = "Rules of the tannery"
        return item_attack, item_defense, special_ability
    elif weapon == "Cage of infinite replays":
        item_attack = 20
        item_defense = 25
        special_ability = "Time to listen"
        return item_attack, item_defense, special_ability
    elif weapon == "Star wand of the King of Needleworks":
        item_attack = 25
        item_defense = 4
        special_ability = "Stitch! Per! Inch!"
        return item_attack, item_defense, special_ability
    elif weapon == "Scissors of the Alterationist":
        item_attack = 20
        item_defense = 7
        special_ability = "Alteration"
        return item_attack, item_defense, special_ability
    elif weapon == "Maw of Blackthread":
        item_attack = 40
        item_defense = 4
        special_ability = "Tangled Black Thread"
        return item_attack, item_defense, special_ability
    elif weapon == "Knife of the Sous Chef":
        item_attack = 23
        item_defense = 5
        special_ability = "Eat yummies and perk up, you hear?"
        return item_attack, item_defense, special_ability
    elif weapon == "Colorful thread of Putty":
        item_attack = 27
        item_defense = 15
        special_ability = "Color Stitch"
        return item_attack, item_defense, special_ability
    elif weapon == "Le Rouge Nail":
        item_attack = 12
        item_defense = 2
        special_ability = "Myofiber denim"
        return item_attack, item_defense, special_ability
    elif weapon == "Duel Distored nails of Le Rouge":
        item_attack = 26
        item_defense = 5
        special_ability = "Changing room"
        return item_attack, item_defense, special_ability
    elif weapon == "Le Rouge Sickle":
        item_attack = 28
        item_defense = 3
        special_ability = "The sickle seeks the slow"
        return item_attack, item_defense, special_ability
    elif weapon == "Whip of Buffet":
        item_attack = 45
        item_defense = 24
        special_ability = "La Moisson"
        return item_attack, item_defense, special_ability


def user_combat(attack, health, defense, charge, enemy_health, enemy_defense, weapon, level):
    """global attack
    global negative_effect
    global ammo
    global counter
    global defense
    global heal
    global change
    global enemy_guard"""
    global item_attack
    global item_defense
    global special_ability
    global basic_attack
    global guard
    while True:
        try:
            print("What will you perform?\n1. attack\n2. special skill\n3. defense\n4. special ability") #Gets what action they wish to do
            action = int(input(""))
            if action > 4 or action < 1:
                print("You really can't do that...")
                continue
        except ValueError:
            print("Please write it as the number associated with it!")
        else:
            break
                   
    if action == 1: #Doing a basic attack on the enemy if they are guarding or not, and changes effects or what is printed out based on the faction choosed
        print("You use your turn to do a basic attack on the enemy.")
        item_attack, item_defense, special_ability = special_abilities(weapon)        
        if level == 65:
            basic_attack = (random.randint(15,30) + item_attack) - enemy_defense
            enemy_health -= basic_attack
        elif level == 56:
            basic_attack = (random.randint(10,25) + item_attack) - enemy_defense
            enemy_health -= basic_attack
        elif level == 50:
            basic_attack = (random.randint(10,20)+item_attack) - enemy_defense
            enemy_health -= basic_attack
        elif level == 45:
            basic_attack = (random.randint(5,20)+item_attack)
        elif level == 37:
            pass
        elif level == 30:
            pass
        elif level == 25:
            pass
        elif level == 20:
            pass
        elif level == 15:
            basic_attack = (random.randint()+item_attack)
            pass
        for i,item in weapon_list(0,15):
            if item == weapon and i <= 7:
                if i <= 2 and i != 3:
                    tremor += random.randint(1,3)
                elif i == 3:
                    tremor += random.randint(2,5)
                else:
                    tremor += random.randint(5,10)
            elif item == weapon and i >= 7:
                if i <= 11 and i != 12:
                    bleed += random.randint(2,6)
                elif i == 12:
                    bleed += random.randint(1,3)
                elif i <= 13 and i != 15:
                    bleed += random.randint(3,7)
                if i == 15:
                    bleed += random.randint(5,15)
            else:
                pass

    elif action == 2:
        if charge >= 10:
            print("You use your special skill")
            charge -= 15
            for i,item in weapon_list(0,15):
                if item == weapon and i <= 7:
                    if i <= 2 and i != 3:
                        tremor += random.randint(1,3)
                        enemy_health -= (random.randint(10,15) + tremor +item_attack)
                        tremor = 0
                    elif i == 3:
                        tremor += random.randint(2,5)
                        enemy_health -= (random.randint(10,20) + tremor + item_attack)
                        tremor = 0
                    elif i == 4:
                        tremor += random.randint(5,10)
                        enemy_health -= (random.randint(25, 40) + (tremor * 2) + item_attack)
                        tremor = 0
                    else:
                        tremor += random.randint(5,10)
                        enemy_health -= (random.randint(15,30)+ tremor + item_attack)
                elif item == weapon and i >= 7:
                    if i <= 11 and i != 12:
                        bleed += random.randint(2,6)
                        enemy_health -= (random.randint(13,25) + item_attack)
                    elif i == 12:
                        bleed += random.randint(1,3)
                        enemy_health -= (random.randint(10,17) + item_attack)
                    elif i <= 13 and i != 15:
                        bleed += random.randint(3,7)
                        enemy_health -= (random.randint(15,30) + item_attack)
                    if i == 15:
                        bleed += random.randint(10,25)
                        enemy_health -= (random.randint(25,45) + (bleed * 2) + item_attack)
                    else:
                        pass
        else:
            print("You are unable to use your special skill...as you don't have 10+ charge\n You consume some health to get to 20 charge.")
            health -= ((20 - charge)(health * 0.03))
            print(f"You now have {health}")
    elif action == 3: 
        print('You use your turn to guard.')
        guard = True
    elif action == 4:
        print("NO")

def enemyCombat(enemy_attack, enemy_health, user_defense, user_health, enemy_charge, enemy_name):
    global patterns
    global skill
    if enemy_name == "Noir salesman":
        patterns = ["Don't touch me", "What's your price range?", "We don't need to do anything...!"]
        skill = patterns[pattern_change]
        if skill == "Don't touch me":
            user_health -= ((random.randint(3,6) + enemy_attack) - user_defense)
            enemy_tremor += random.randint(1,5)
            pattern_change += 1
        elif skill == "What's your price range?":
            user_health -= ((random.randint(4,8)+ enemy_attack) - user_defense)
            pattern_change += 1
        elif skill == "we don't need to do anything":
            user_health -= ((random.randint(5,10) + enemy_attack) - user_defense)
            pattern_change = 0
    elif enemy_name == "Gustavo": 
        pass
    elif enemy_name == "Le Rouge salesman":
        pass
    elif enemy_name == "Four Legs":
        pass
    elif enemy_name == "One Leg":
        pass
    elif enemy_name == "Sous Chef":
        pass
    elif enemy_name == "L'Inamovible":
        pass
    elif enemy_name == "King of Needleworks":
        pass
    elif enemy_name == "Crimson God[Inchoate Life]":
        pass

    return user_health, enemy_health, pattern_change

def warden(current_path, choice):
    pass

   
