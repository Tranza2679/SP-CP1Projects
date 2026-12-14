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
attack = 5
user_health = 50
defense = 3
ally_pattern_change = 0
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


def user_combat(attack, health, charge, enemy_health, enemy_defense, weapon, level):
    global item_attack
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
        while True:
            try:
                action = str(input("Will you use your skill to clash with the enemy's skill or will you do an unopposed attack")).strip()
                if action != "clash" and action != "unopposed":
                    print("Note please just write clash or unopposed.")
                    continue
            except:
                print("You are unable to do that")
            else:
                break
        item_attack, item_defense, special_ability = special_abilities(weapon)        
        if level == 65:
            basic_attack = (random.randint(15,30) + item_attack + attack) - enemy_defense
            if action == "clash":
                return basic_attack, action
            else:
                enemy_health -= basic_attack
        elif level == 56:
            basic_attack = (random.randint(10,25) + item_attack + attack) - enemy_defense
            if action == "clash":
                return basic_attack, action
            else:
                enemy_health -= basic_attack
        elif level == 50:
            basic_attack = (random.randint(10,20)+item_attack + attack) - enemy_defense
            if action == "clash":
                return basic_attack, action
            else:
                enemy_health -= basic_attack
        elif level == 45:
            basic_attack = (random.randint(5,20)+item_attack + attack) - enemy_defense 
            if action == "clash":
                return basic_attack, action
            else:
                enemy_health -= basic_attack
        elif level == 37:
            basic_attack = (random.randint(5,20)+item_attack + attack) - enemy_defense 
            enemy_health -= basic_attack
        elif level == 30:
            basic_attack = (random.randint(5,20)+item_attack + attack) - enemy_defense 
            if action == "clash":
                return basic_attack, action
            else:
                enemy_health -= basic_attack
        elif level == 25:
            basic_attack = (random.randint(5,20)+item_attack + attack) - enemy_defense 
            if action == "clash":
                return basic_attack, action
            else:
                enemy_health -= basic_attack
        elif level == 20:
            basic_attack = (random.randint(5,20)+item_attack + attack) - enemy_defense 
            if action == "clash":
                return basic_attack, action
            else:
                enemy_health -= basic_attack
        elif level == 15:
            basic_attack = (random.randint(5,20)+item_attack + attack) - enemy_defense 
            if action == "clash":
                return basic_attack, action
            else:
                enemy_health -= basic_attack
        for i,item in weapon_list(0,15):
            if item == weapon and i <= 7:
                if i <= 2 and i != 3:
                    tremor += random.randint(1,3)
                elif i == 3:
                    tremor += random.randint(2,5)
                else:
                    tremor += random.randint(5,10)
                print(f"You inflicted {tremor} tremor on the enemy")
            elif item == weapon and i >= 7:
                if i <= 11 and i != 12:
                    bleed += random.randint(2,6)
                elif i == 12:
                    bleed += random.randint(1,3)
                elif i <= 13 and i != 15:
                    bleed += random.randint(3,7)
                elif i == 15:
                    bleed += random.randint(5,15)
                print(f"You inflicted {bleed} bleed on the enemy")
            else:
                pass
        charge += random.randint(3,5)
        print(f"Your attack did {basic_attack} damage")
        return enemy_health, health, tremor, bleed, charge

    elif action == 2:
        if charge >= 10:
            print("You use your special skill")
            charge -= 10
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
        print('You use your turn to guard and gain some charge.')
        guard = True
        charge += 7
    elif action == 4:
        if special_ability == "Un, Deux":
            print(f"You use your special ability: {special_ability}")
            basic_attack += (random.randint(1,4) + attack + item_attack) 
            enemy_health -= basic_attack
            tremor += 3
            basic_attack += (random.randint(1,4) + attack + item_attack) 
            enemy_health -= basic_attack
            tremor += 3
            print(f"The enemy now has {enemy_health} health remaining, and {tremor} tremor")
        elif special_ability == "Le Noir: Fabric":
            print(f"You use your special ability: {special_ability}")
            shield_health += (attack + defense + item_attack + tremor)
            print(f"Gain Shield health by attack, defense, and tremor: {shield_health}")
        elif special_ability == "Ushering Custommer":
            print(f"You use your special ability: {special_ability}")
            tremor += (random.randint(4,8) + attack)
            enemy_health -= tremor
            print(f"You deal damage based on tremor on target. The enemy now has {enemy_health} health remaining and {tremor} tremor")
        elif special_ability == "Feedback":
            print(f"You use your special ability: {special_ability}")
            tremor *= 2
            shield_health += int((tremor + defense)/ 2)
            print(f"You multiply the tremor on the target by 2. Current Tremor: {tremor}. Gain Shield health bby tremor and defense divided by 2. Current Shield health: {shield_health}")
        elif special_ability == "The Lord's Will and Values Be With Us":
            print(f"You use your special ability: {special_ability}")
            tremor *= 2
            shield_health +=(tremor+defense)
            enemy_health -= shield_health
            print(f"You multiple tremor by 2. Current tremor: {tremor}. You gain shield health by tremor and defense")

    
    if enemy_bleed >= 0:
        health -= enemy_bleed
    return enemy_health, health, guard


def enemyCombat(enemy_attack, enemy_health, user_defense, user_health, enemy_name):
    global patterns
    global skill
    if enemy_name == "Noir salesman":
        patterns = ["Don't touch me", "What's your price range?", "We don't need to do anything...!"]
        skill = patterns[pattern_change]
        if skill == "Don't touch me":
            user_health -= ((random.randint(3,6) + enemy_attack) - user_defense)
            enemy_tremor += random.randint(1,5)
            pattern_change += 1
            print(f"Next Skill to be used: {skill}")
        elif skill == "What's your price range?":
            user_health -= ((random.randint(4,8)+ enemy_attack) - user_defense)
            enemy_tremor += random.randint(1,5)
            pattern_change += 1
            print(f"Next Skill to be used: {skill}")
        elif skill == "we don't need to do anything...!":
            user_health -= ((random.randint(5,10) + enemy_attack + enemy_tremor) - user_defense)
            pattern_change = 0
            print(f"Next Skill to be used: {skill}")
        return user_health, enemy_tremor
    elif enemy_name == "Random Kaki":
        patterns = ["It's mine!", "You won't take this from me!", "It's all mine!"]
        skill = patterns[pattern_change]
        if skill == "it's mine!":
            user_health -= ((random.randint(3,5) + enemy_attack) - user_defense)
            enemy_bleed += random.randint(1,5)
            pattern_change += 1
            print(f"Next Skill to be used: {skill}")
        elif skill == "You won't take this from me!":
            user_health -= ((random.randint(4,6)+ enemy_attack) - user_defense)
            enemy_bleed += random.randint(1,5)
            pattern_change += 1
            print(f"Next Skill to be used: {skill}")
        elif skill == "It's all mine!":
            user_health -= ((random.randint(5,10) + enemy_attack) - user_defense)
            pattern_change = 0
            print(f"Next Skill to be used: {skill}")
        return user_health, enemy_tremor
    elif enemy_name == "Gustave": 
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

    if bleed >= 1:
        enemy_health -= bleed

    return user_health, enemy_health, pattern_change,enemy_tremor, enemy_bleed

def pwie(user,health, attack, charge, ally_charge, item_one, item_two, enemy_health):
    global pattern
    global skill 
    pattern = ["Don't get hurty", "Go away", "Perk Up", "Crimson Nail", "Bapatism of Crimson Nails"]
    skill = pattern[ally_pattern_change]
    if skill == "Don't get hurty":
        user += (random.randint(10, 15) + attack)
        ally_charge += random.randint(1,3)
    elif skill == "Go away":
        if item_two == True:
            enemy_health -= (random.randint(10,20) + attack)
            ally_charge += random.randint(3,5)
            bleed += random.randint(5,8)
            ally_pattern_change += 1
        elif item_two == False:
            enemy_health -= (random.randint(7,14) + attack)
            ally_charge += random.randint(1,3)
            bleed += random.randint(3,5)
            ally_pattern_change += 1
    elif skill == "Perk Up":
        user += (random.randint(15,25) + attack)
        ally_charge += random.randint(1,5)
        ally_pattern_change += 1
    elif skill == "Crimson Nail":
        if item_one == True:
            enemy_health -=(random.randint(7,14) + attack)
            bleed += random.randint(3,5)
            enemy_health -=(random.randint(7,14) + attack)
            bleed += random.randint(3,5)
            ally_charge += random.randint(3,5)
            ally_pattern_change += 1
        else:
            enemy_health -= (random.randint(3,7) + attack)
            bleed += random.randint(1,3)
            enemy_health -= (random.randint(3,7) + attack)
            bleed += random.randint(1,3)
            ally_charge += random.randint(1,2)
            ally_pattern_change += 1
    elif skill == "Bapatism of Crimson Nails":
        if item_two == True:
            enemy_health -= (random.randint(3,7) + attack + ally_charge)
            bleed += random.randint(3,7)
            enemy_health -= (random.randint(3,7) + attack + ally_charge)
            bleed += random.randint(3,7)
            enemy_health -= (random.randint(3,7) + attack + ally_charge)
            bleed += random.randint(3,7)
            ally_pattern_change = 0
            ally_charge = 0
        else:
            enemy_health -= (random.randint(1,5) + attack + ally_charge)
            bleed += random.randint(1,5)
            enemy_health -= (random.randint(1,5) + attack + ally_charge)
            bleed += random.randint(1,5)
            enemy_health -= (random.randint(1,5) + attack + ally_charge)
            bleed += random.randint(1,5)
            ally_pattern_change = 0
            ally_charge = 0
    return ally_pattern_change, bleed, enemy_health, ally_charge

def warden(current_path, choice):
    if current_path == 'Le Kaki':
        warden_fight = True
    else:
        warden_fight = False

    if choice == True and warden_fight == True:
        return 1
    elif choice == True and warden_fight != True:
        return 2
    else:
        return 3

def shop(items_list, cost, money, money_spent):
    items_cost = {

    }
    bought = []
    for item, c in zip(items_list, cost):
        print(f"{item}:{c}")
        items_cost[item] = c
    while True:
        while True:
            try:
                user_input = str(input("Will you buy anything? (Y/N):")).upper().strip()
                if user_input not in ("Y", "N"):
                    print("Please write Y or N")
                    continue
            except:
                print("You can't do that")
            else:
                break
        if user_input == "Y":
            while True:
                try:
                    get = str(input('What will you buy? '))
                    if get not in items:
                        print("That is not an avaiable item.")
                        continue
                    elif get in bought:
                        print("You already bought that item.")
                except:
                    print("You can't write that")
                else:
                    break
            cost_item = items_cost[get]
            if cost_item > money:
                print("You are unable to buy that as it costs too much.")
            else:
                money -= cost_item
                money_spent += cost_item
                bought.append(get)
                print(f"Bought {get}. Remaining money: {money}")
        else:
            break
    return money, money_spent, bought

def add_items(items_list, health, attack, defense, min, max):
    for item in items_list:
        items.append(item)
        stat = random.randint(1,3)
        if stat == 1:
            health += random.randint(min,max)
        elif stat == 2:
            attack += random.randint(min,max)
        elif stat == 3:
            defense += random.randint(min, max)
    return health, attack, defense

def find_rank(money_spent):
    if money_spent >= 8371:
        print("You are currently Diamond Tier")
        level = 65
    elif money_spent >= 5361:
        print("You are currently Onyx Tier")
        level = 56
    elif money_spent >= 4311:
        print("You are currently Sapphire Tier")
        level = 50
    elif money_spent >= 3231:
        print("You are currently Ruby Tier")
        level = 45
    elif money_spent >= 2681:
        print("You are currently Emerald Tier")
        level = 37
    elif money_spent >= 2221:
        print("You are currently Amber Tier")
        level = 32
    elif money_spent >= 860:
        print("You are currently Amethyst Tier")
        level = 20
    else:
        print("You are currently Topaz Rank")
        level = 15
    return level
    


            

def objectives(path,num_use, complete,num_remove, first_time):
    if path == "Le Noir" and first_time == True:
        objectives = ["Browse the clothing display", "Fend off hostile Noir Employee", "Head to the Rouges' store", "Find a Huge Needle", "Go shopping for clothes", "To the escalator", "Take the escalator", "Go to boutique du Rouge", "Talk to the 3F manager", "Grab Audiotape", "Show audiotape to L'inamovible", "Go to alteration shop", "Go to Maison de Noir." "Explore 4F", "Meet the owner of the furniture hall", "Deliver the new clothes to the Arc Floor Lamp", "Take more clothes from happy closet", "Deliver the clothes to the furnishings", "Return to happy closet", "Bring the noirs up to speed", "Head to the basement", "Go to the food court", "Fight Sous Chef", "Visit Boucher", "Bring back the cut of meat Boucher wants", "Head to B2F", "Explore B2F", "Head to the Skein nest", "Head to the dye house", "Find Naked and negotiate", "Ask palette for the special dye", "Burst the tears at the dye storage", "Trade with Naked for the golden dye", "Return to the B2F floor manager", "Hold off the intruders"]
        return objectives
    elif path == 'Le Noir' and complete == False:
        print(objectives[num_use])
    elif path == 'Le Noir' and complete == True:
        del objectives[num_remove]
    else:
        pass

def floor_one(current_path, first_time):
    if current_path == "Le Noir" and first_time == True:
        print("You wake up in the middle of a department store. Moments before, you were sentenced to death for returning back to where you were born")
        current_location = "Casualwear Hall"
    else:
        pass

    while True:
        if current_path == "Le Noir":
            if current_location == "Casualwear Hall":
                if first_time == True:
                    print("You see a mysterious person in a black hooded cloak walk towards you. \"You're new here aren't you? Well since I'm so kind I'll fill you in with some information. This here is the Grand Magasin Sisyphe, the punishment for people like you. You should probably put some better clothes on, but what do I know, and I have a feeling you're already familar with this place.\"")
                    first_time = False
                print("You see a bunch of people walking around wearing rags of sorts.")
                print("You notice a map of where you can go. It says that you are currently in the Casualwear hall. The places you can go is the beauty hall, the Le Rouge Contemporary hall and Le Noir Contempory hall.")

            elif current_location == "Beauty Hall":
                print("You go to the Beauty Hall. There's nothing really notable here. You see the same people in ragged clothes with jars as they endlessely attempt to find eyeballs. One of these people notice you.")
                print("Initiate Combat.")
                enemy_health = 40
                enemy_defense = 2
                enemy_attack = 4
                while True:
                    enemy_health, user_health, tremor, bleed, preservation = user_combat(attack, user_health, preservation, enemy_health, enemy_defense, "Gaunlet", level=15)
                    user_health, enemy_health, pattern_change, enemy_tremor, enemy_bleed = enemyCombat(enemy_attack,defense,user_health, "Random Kaki")

            elif current_location == "Le Rouge Contemporary Hall":
                print("dih")
            elif current_location == "Le Noir Contemporary Hall":
                print("Poop")
            while True:
                try:
                    where_to_go = input("Where will you go from these locations: ").title().strip()
                    if where_to_go != "Beauty Hall" and where_to_go != "Le Rouge Contemporary Hall" and where_to_go != "Le Noir Contemporary Hall" and where_to_go != 'Casualwear Hall':
                        print("It seems you can't go there...")
                        continue
                    elif where_to_go == current_location:
                        print("Aren't you already there?")
                except:
                    print("That's not an option you have, isn't it?")
                else:
                    break
            current_location = where_to_go

def floor_two(current_path,conditionals):
    if current_path == "Le Noir":
        print("As you head up the elevator. You find yourself in an area compossed of mostly red.")
        current_location = "elevator room"
        if current_location == "elevator room" and conditionals == True:
            print("There you see the entrance of the Luxury Hall and many Seniors of Le Rouge. The seniors seem to be destroying bodies of people who were with Le Noir. Interestingly you see")

            


"""def map(location):
    while True:
        try:
            where_to_go = str(input("Where will you go?"))
            if where_to_go not in gms_map["FLoor one"].keys() or where_to_go not in gms_map["Floor two"].keys() or where_to_go not in gms_map[]"""

floor_one("Le Noir", True)