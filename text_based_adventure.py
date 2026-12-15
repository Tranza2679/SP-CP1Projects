#Santiago Pineda, Text based adventure
import random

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
special_ability = ""
item_attack = 0
item_defense = 0
guard = False
current_weapon = ""
items = []
weapons_list_owned = []
weapon_list = [
    "Gaunlet",
    "Noir handbag",
    "Noir cane",
    "Noir shoe",
    "Hammer of the Le Noir Brand manager",
    "Umbrella of the B3F manager",
    "Cage of infinite replays",
    "Scissors of the Alterationist",
    "Star wand of the King of Needleworks",
    "Maw of Blackthread",
    "Colorful thread of Putty",
    "Knife of the Sous Chef",
    "Le Rouge Nail",
    "Duel Distored nails of Le Rouge",
    "Le Rouge Sickle",
    "Whip of Buffet",
]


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
    elif weapon == "Noir cane":
        item_attack = 6
        item_defense = 8
        special_ability = "Ushering Custommer"
    elif weapon == "Noir shoe":
        item_attack = 10
        item_defense = 7
        special_ability = "Feedback"
    elif weapon == "Hammer of the Le Noir Brand manager":
        item_attack = 34
        item_defense = 40
        special_ability = "The Lord's Will and Values Be With Us"
    elif weapon == "Umbrella of the B3F manager":
        item_attack = 33
        item_defense = 27
        special_ability = "Rules of the tannery"
    elif weapon == "Cage of infinite replays":
        item_attack = 20
        item_defense = 25
        special_ability = "Time to listen"
    elif weapon == "Star wand of the King of Needleworks":
        item_attack = 25
        item_defense = 4
        special_ability = "Stitch! Per! Inch!"
    elif weapon == "Scissors of the Alterationist":
        item_attack = 20
        item_defense = 7
        special_ability = "Alteration"
    elif weapon == "Maw of Blackthread":
        item_attack = 40
        item_defense = 4
        special_ability = "Tangled Black Thread"
    elif weapon == "Colorful thread of Putty":
        item_attack = 27
        item_defense = 15
        special_ability = "Color Stitch"
    elif weapon == "Le Rouge Nail":
        item_attack = 12
        item_defense = 2
        special_ability = "Myofiber denim"
    elif weapon == "Duel Distored nails of Le Rouge":
        item_attack = 26
        item_defense = 5
        special_ability = "Changing room"
    elif weapon == "Le Rouge Sickle":
        item_attack = 28
        item_defense = 3
        special_ability = "The sickle seeks the slow"
    elif weapon == "Whip of Buffet":
        item_attack = 45
        item_defense = 24
        special_ability = "La Moisson"
    else:
        item_attack = 0
        item_defense = 0
        special_ability = ""

    return item_attack, item_defense, special_ability


def user_combat(attack, health, charge, enemy_health, enemy_defense, weapon, level):
    global item_attack
    global item_defense
    global special_ability
    global guard
    global tremor
    global bleed
    global enemy_bleed

    shield_health = 0
    basic_attack = 0
    item_attack, item_defense, special_ability = special_abilities(weapon)

    while True:
        try:
            print("What will you perform?\n1. attack\n2. special skill\n3. defense\n4. special ability")
            action = int(input(""))
            if action > 4 or action < 1:
                print("You really can't do that...")
                continue
        except ValueError:
            print("Please write it as the number associated with it!")
        else:
            break

    if action == 1:
        print("You use your turn to do a basic attack on the enemy.")

        if level == 65:
            roll = random.randint(15, 30)
        elif level == 56:
            roll = random.randint(10, 25)
        elif level in (50, 45, 37, 30, 25, 20, 15):
            roll = random.randint(5, 20)
        else:
            roll = random.randint(5, 15)

        basic_attack = (roll + item_attack + attack) - enemy_defense
        if basic_attack < 0:
            basic_attack = 0
        enemy_health -= basic_attack

        for i, item in enumerate(weapon_list):
            if item == weapon and i <= 7:
                if i <= 2:
                    tremor += random.randint(1, 3)
                elif i == 3:
                    tremor += random.randint(2, 5)
                else:
                    tremor += random.randint(5, 10)
                print(f"You inflicted {tremor} tremor on the enemy")
            elif item == weapon and i >= 8:
                if i <= 11:
                    bleed += random.randint(2, 6)
                elif i == 12:
                    bleed += random.randint(1, 3)
                elif i <= 14:
                    bleed += random.randint(3, 7)
                else:
                    bleed += random.randint(5, 15)
                print(f"You inflicted {bleed} bleed on the enemy")

        charge += random.randint(3, 5)
        print(f"Your attack did {basic_attack} damage")

    elif action == 2:
        if charge >= 10:
            print("You use your special skill")
            charge -= 10
            for i, item in enumerate(weapon_list):
                if item == weapon and i <= 7:
                    if i <= 2:
                        tremor += random.randint(1, 3)
                        enemy_health -= random.randint(10, 15) + tremor + item_attack
                        tremor = 0
                    elif i == 3:
                        tremor += random.randint(2, 5)
                        enemy_health -= random.randint(10, 20) + tremor + item_attack
                        tremor = 0
                    elif i == 4:
                        tremor += random.randint(5, 10)
                        enemy_health -= random.randint(25, 40) + (tremor * 2) + item_attack
                        tremor = 0
                    else:
                        tremor += random.randint(5, 10)
                        enemy_health -= random.randint(15, 30) + tremor + item_attack
                elif item == weapon and i >= 8:
                    if i <= 11:
                        bleed += random.randint(2, 6)
                        enemy_health -= random.randint(13, 25) + item_attack
                    elif i == 12:
                        bleed += random.randint(1, 3)
                        enemy_health -= random.randint(10, 17) + item_attack
                    elif i <= 14:
                        bleed += random.randint(3, 7)
                        enemy_health -= random.randint(15, 30) + item_attack
                    else:
                        bleed += random.randint(10, 25)
                        enemy_health -= random.randint(25, 45) + (bleed * 2) + item_attack
        else:
            print("You are unable to use your special skill...as you don't have 10+ charge\nYou consume some health to get to 20 charge.")
            health -= (20 - charge) * (health * 0.03)
            charge = 20
            print(f"You now have {health}")

    elif action == 3:
        print("You use your turn to guard and gain some charge.")
        guard = True
        charge += 7

    elif action == 4:
        if special_ability == "Un, Deux":
            print(f"You use your special ability: {special_ability}")
            hit1 = random.randint(1, 4) + attack + item_attack
            enemy_health -= hit1
            tremor += 3
            hit2 = random.randint(1, 4) + attack + item_attack
            enemy_health -= hit2
            tremor += 3
            print(f"The enemy now has {enemy_health} health remaining, and {tremor} tremor")
        elif special_ability == "Le Noir: Fabric":
            print(f"You use your special ability: {special_ability}")
            shield_health += attack + defense + item_attack + tremor
            print(f"Gain Shield health by attack, defense, and tremor: {shield_health}")
        elif special_ability == "Ushering Custommer":
            print(f"You use your special ability: {special_ability}")
            tremor += random.randint(4, 8) + attack
            enemy_health -= tremor
            print(f"You deal damage based on tremor on target. The enemy now has {enemy_health} health remaining and {tremor} tremor")
        elif special_ability == "Feedback":
            print(f"You use your special ability: {special_ability}")
            tremor *= 2
            shield_health += int((tremor + defense) / 2)
            print(f"You multiply the tremor on the target by 2. Current Tremor: {tremor}. Gain Shield health by tremor and defense divided by 2. Current Shield health: {shield_health}")
        elif special_ability == "The Lord's Will and Values Be With Us":
            print(f"You use your special ability: {special_ability}")
            tremor *= 2
            shield_health += tremor + defense
            enemy_health -= shield_health
            print(f"You multiply tremor by 2. Current tremor: {tremor}. You gain shield health by tremor and defense")

    if enemy_bleed > 0:
        health -= enemy_bleed
        if enemy_bleed >= 75:
            enemy_bleed /= 2

    return enemy_health, health, tremor, bleed, charge, guard


def apply_enemy_damage(dmg, user_health):
    global guard
    if dmg < 0:
        dmg = 0
    if guard:
        dmg //= 2
        guard = False
        print(f"Guarding reduced incoming damage to {dmg}!")
    return user_health - dmg


def enemyCombat(enemy_attack, enemy_health, user_defense, user_health, enemy_name):
    global pattern_change
    global enemy_tremor
    global enemy_bleed
    global bleed

    if enemy_name == "Noir salesman":
        patterns = ["Don't touch me", "What's your price range?", "We don't need to do anything...!"]
        pattern_change %= len(patterns)
        skill = patterns[pattern_change]
        if skill == "Don't touch me":
            dmg = (random.randint(3, 6) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            enemy_tremor += random.randint(1, 5)
            pattern_change += 1
        elif skill == "What's your price range?":
            dmg = (random.randint(4, 8) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            enemy_tremor += random.randint(1, 5)
            pattern_change += 1
        elif skill == "We don't need to do anything...!":
            dmg = (random.randint(5, 10) + enemy_attack + enemy_tremor) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            pattern_change = 0
        print(f"Skill used: {skill}")

    elif enemy_name == "Random Kaki":
        patterns = ["It's mine!", "You won't take this from me!", "It's all mine!"]
        pattern_change %= len(patterns)
        skill = patterns[pattern_change]
        if skill == "It's mine!":
            dmg = (random.randint(3, 5) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            enemy_bleed += random.randint(1, 5)
            pattern_change += 1
        elif skill == "You won't take this from me!":
            dmg = (random.randint(4, 6) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            enemy_bleed += random.randint(1, 5)
            pattern_change += 1
        elif skill == "It's all mine!":
            dmg = (random.randint(5, 10) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            pattern_change = 0
        print(f"Skill used: {skill}")

    elif enemy_name == "Gustave":
        patterns = ["It's mine!", "You won't take this from me!", "It's all mine!"]
        pattern_change %= len(patterns)
        skill = patterns[pattern_change]
        if skill == "It's mine!":
            dmg = (random.randint(3, 5) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            enemy_bleed += random.randint(1, 5)
            pattern_change += 1
        elif skill == "You won't take this from me!":
            dmg = (random.randint(4, 6) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            enemy_bleed += random.randint(1, 5)
            pattern_change += 1
        elif skill == "It's all mine!":
            dmg = (random.randint(5, 10) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            pattern_change = 0
        print(f"Skill used: {skill}")

    elif enemy_name == "Le Rouge salesman":
        patterns = ["Stictching", "Stamping", "Agressive Marketing"]
        pattern_change %= len(patterns)
        skill = patterns[pattern_change]
        if skill == "Stictching":
            dmg = (random.randint(4, 6) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            enemy_bleed += random.randint(1, 5)
            pattern_change += 1
        elif skill == "Stamping":
            dmg = (random.randint(7, 9) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            enemy_bleed += random.randint(1, 5)
            pattern_change += 1
        elif skill == "Agressive Marketing":
            dmg = (random.randint(7, 14) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            pattern_change = 0
        print(f"Skill used: {skill}")

    elif enemy_name == "L'Inamovible":
        patterns = ["I hear it...", "My faith wasn't in vain!", "Scrape! Flay! Peel!"]
        pattern_change %= len(patterns)
        skill = patterns[pattern_change]
        if skill == "I hear it...":
            dmg = (random.randint(8, 10) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            enemy_bleed += random.randint(3, 7)
            pattern_change += 1
        elif skill == "My faith wasn't in vain!":
            dmg = (random.randint(7, 14) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            enemy_bleed += random.randint(3, 7)
            pattern_change += 1
        elif skill == "Scrape! Flay! Peel!":
            dmg = (random.randint(10, 20) + enemy_attack) - user_defense
            user_health = apply_enemy_damage(dmg, user_health)
            enemy_bleed += random.randint(3, 7)
            pattern_change = 0
        print(f"Skill used: {skill}")

    if bleed >= 1:
        enemy_health -= bleed
    print(f"Current enemy health: {enemy_health}")

    return user_health, enemy_health, pattern_change, enemy_tremor, enemy_bleed


def warden(current_path, choice):
    warden_fight = current_path == "Le Kaki"
    if choice and warden_fight:
        return 1
    elif choice and not warden_fight:
        return 2
    else:
        return 3


def shop(items_list, cost, money, money_spent):
    items_cost = {}
    bought = []
    for item, c in zip(items_list, cost):
        print(f"{item}:{c}")
        items_cost[item] = c

    while True:
        while True:
            user_input = input("Will you buy anything? (Y/N):").upper().strip()
            if user_input not in ("Y", "N"):
                print("Please write Y or N")
                continue
            break

        if user_input == "Y":
            while True:
                get = input("What will you buy? ").strip()
                if get not in items_cost:
                    print("That is not an available item.")
                    continue
                elif get in bought:
                    print("You already bought that item.")
                    continue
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


def add_items(items_list, health, attack, defense, min_val, max_val):
    for item in items_list:
        items.append(item)
        stat = random.randint(1, 3)
        if stat == 1:
            health += random.randint(min_val, max_val)
        elif stat == 2:
            attack += random.randint(min_val, max_val)
        elif stat == 3:
            defense += random.randint(min_val, max_val)
    return health, attack, defense, items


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


def fight_loop(enemy_name, enemy_health, enemy_attack, enemy_defense, battle_level, reward_eyeballs=80):
    global tremor, bleed, user_health, guard, enemy_tremor, enemy_bleed, preservation, pattern_change, eyeballs
    while enemy_health > 0 and user_health > 0:
        enemy_health, user_health, tremor, bleed, preservation, guard = user_combat(
            attack, user_health, preservation, enemy_health, enemy_defense, "Gaunlet", battle_level
        )
        if enemy_health <= 0:
            print("Battle won.")
            eyeballs += reward_eyeballs
            return True
        user_health, enemy_health, pattern_change, enemy_tremor, enemy_bleed = enemyCombat(
            enemy_attack, enemy_health, defense, user_health, enemy_name
        )
        if user_health <= 0:
            print("REDITUS")
            print("You return to the start of the floor...")
            user_health = 50
            tremor = 0
            bleed = 0
            enemy_tremor = 0
            enemy_bleed = 0
            pattern_change = 0
            return False
    return False


def floor_one(current_path, first_time):
    global tremor
    global bleed
    global user_health
    global guard
    global enemy_tremor
    global enemy_bleed
    global preservation
    global pulsation
    global pattern_change
    global weapon
    global eyeballs
    global eyeballs_spent
    global attack
    global defense
    global items

    current_location = "Casualwear Hall"
    encounter_one = True
    noir_cleared = False

    while True:
        if current_path == "Le Noir":
            if current_location == "Casualwear Hall":
                if first_time:
                    print("You wake up in the middle of a department store. Moments before, you were sentenced to death for returning back to where you were born")
                    print("You see a mysterious person in a black hooded cloak walk towards you. \"You're new here aren't you? Well since I'm so kind I'll fill you in with some information. This here is the Grand Magasin Sisyphe, the punishment for people like you. You should probably put some better clothes on, but what do I know, and I have a feeling you're already familar with this place.\"")
                    weapon = "Gaunlet"
                    if weapon not in weapons_list_owned:
                        weapons_list_owned.append(weapon)
                print("You see a bunch of people walking around wearing rags of sorts.")
                print("You notice a map of where you can go. It says that you are currently in the Casualwear hall. The places you can go is the beauty hall, the Le Rouge Contemporary hall, Le Noir Contemporary hall, and Escalator.")

            elif current_location == "Beauty Hall" and encounter_one:
                print("You go to the Beauty Hall. There's nothing really notable here. You see the same people in ragged clothes with jars as they endlessely attempt to find eyeballs. One of these people notice you.")
                print("Initiate Combat.")
                enemy_health = 40
                enemy_defense = 2
                enemy_attack = 3
                user_death = False
                if first_time:
                    print("Just before you fight, you hear a sweet and charming voice. \"Welcome new customer to the Grand Magasin Sisyphe! Since you are new to this place, I'll explain how this world works for you. In combat you have 4 options: 1 will basic attack, 2 will use a special attack that requires at least 10 charge to use, 3 will have you use your guard and gain some charge, and 4 will have you use your special ability based on the weapon! Oh ma puce, you must be wondering what I mean by charge, simply put it will be considered either preservation or pulsation based on your weapon and it acts as a resource that allows you to use certain skills. Now there are two statuses you will see here, tremor and bleed. Tremor deals damage based on its amount when you use an attack that bursts it, and bleed deals damage based on its amount after your turn ends. Well ma puce, I will see you later, I hope you understand how this world works.")
                while enemy_health > 0 and user_health > 0:
                    enemy_health, user_health, tremor, bleed, preservation, guard = user_combat(attack, user_health, preservation, enemy_health, enemy_defense, "Gaunlet", level=15)
                    if enemy_health <= 0:
                        print("Battle won.")
                        encounter_one = False
                        eyeballs += 100
                        break
                    user_health, enemy_health, pattern_change, enemy_tremor, enemy_bleed = enemyCombat(enemy_attack, enemy_health, defense, user_health, "Random Kaki")
                    if user_health <= 0:
                        print("REDITUS")
                        print("You return to the start of the floor...")
                        user_death = True
                if user_death:
                    user_health = 50
                    tremor = 0
                    bleed = 0
                    enemy_tremor = 0
                    enemy_bleed = 0
                    pattern_change = 0
                    current_location = "Casualwear Hall"
                    continue
                else:
                    pass
            elif current_location == "Beauty Hall":
                print("You go to the Beauty Hall. There's nothing really notable here. You see the same people in ragged clothes with jars as they endlessely attempt to find eyeballs")
            elif current_location == "Le Rouge Contemporary Hall":
                print("You see a strange looking lady. She addresses herself as Quillian. She says how she is a member of Le Rouge, and how their fashion surpasses that of Le Noir. She seems to have a shop of sorts")
                while True:
                    try:
                        choice = int(input("What will you do? 1.Buy from her\n 2. Kill her\n 3.Interact more\n"))
                        if choice <= 0 or choice > 3:
                            print("You are unable to do that.")
                            continue
                    except:
                        print("You can't do that option.")
                    else:
                        break
                if choice == 1:
                    print("You decide to buy items from her shop.")
                    item_list = ["Le Rouge Contemporary Socks", "Le Rouge Contemporary Zipper", "Le Rouge Contemporary Cap", "Out-of-style Rouge Clothing", "Le Rouge Contemporary Gloves"]
                    cost_list = [20, 30, 50, 10, 40]
                    eyeballs, eyeballs_spent, item_got = shop(item_list, cost_list, eyeballs, eyeballs_spent)
                    user_health, attack, defense, items = add_items(item_got, user_health, attack, defense, 1, 3)
                elif choice == 2:
                    print("You kill her without much difficulty. Though you feel a chill run down your spine.")
                    consequence = warden("Le Noir", True)
                    if consequence == 2:
                        print("You feel a hand grab your neck. You wake up soon later, back to where you started...")
                else:
                    print("You learn more about the Rouges. You learn of the abscence of their voice. Though when you ask for more it seems she does not want to give you more info.")

            elif current_location == "Le Noir Contemporary Hall":
                print("You enter the Le Noir Contemporary Hall.")
                if not noir_cleared:
                    won = fight_loop("Noir salesman", 45, 4, 2, battle_level=15, reward_eyeballs=80)
                    if won:
                        noir_cleared = True
                    else:
                        current_location = "Casualwear Hall"
                        continue
                else:
                    print("The Noir salesman is no longer here.")

            elif current_location == "Escalator":
                print("You take the escalator upward to Floor 2.")
                return True

            while True:
                where_to_go = input("Where will you go from these locations: ").title().strip()
                if where_to_go not in ("Beauty Hall", "Le Rouge Contemporary Hall", "Le Noir Contemporary Hall", "Casualwear Hall", "Escalator"):
                    print("It seems you can't go there...")
                    continue
                elif where_to_go == current_location:
                    print("Aren't you already there?")
                    continue
                break
            current_location = where_to_go
        else:
            break
    return False


def floor_two(current_path, conditionals):
    global eyeballs, eyeballs_spent, user_health, attack, defense, items

    if current_path == "Le Noir":
        print("As you head up the elevator. You find yourself in an area compossed of mostly red.")
        current_location = "Elevator Room"
        if current_location == "Elevator Room" and conditionals:
            print("There you see the entrance of the Luxury Hall and many Seniors of Le Rouge. The seniors seem to be destroying bodies of people who were with Le Noir.")

        rouge_cleared = False

        while True:
            while True:
                where_to_go = input("Where will you go on Floor 2 (Elevator Room, Luxury Hall, Crimson Hall, Floor 3 Escalator): ").title().strip()
                if where_to_go not in ("Elevator Room", "Luxury Hall", "Crimson Hall", "Floor 3 Escalator"):
                    print("It seems you can't go there...")
                    continue
                elif where_to_go == current_location:
                    print("Aren't you already there?")
                    continue
                break

            current_location = where_to_go
            if current_location == "Elevator Room":
                print("Seniors of Le Rouge watch the entrance of the Luxury Hall.")
            elif current_location == "Luxury Hall":
                print("You step into the Luxury Hall.")
                print("But you are blocked by the Le Rouge Brand manager")
            elif current_location == "Crimson Hall":
                print("Crimson displays line the hall.")
                if not rouge_cleared:
                    won = fight_loop("Le Rouge salesman", 50, 5, 3, battle_level=20, reward_eyeballs=90)
                    if won:
                        rouge_cleared = True
                else:
                    item_list = ["Crimson Ribbon", "Red Cufflink", "Crimson Scarf"]
                    cost_list = [25, 35, 45]
                    eyeballs, eyeballs_spent, item_got = shop(item_list, cost_list, eyeballs, eyeballs_spent)
                    user_health, attack, defense, items = add_items(item_got, user_health, attack, defense, 2, 4)
            elif current_location == "Floor 3 Escalator":
                print("You step onto the escalator to Floor 3.")
                return True

    return False


def floor_three(current_path):
    global eyeballs, eyeballs_spent, user_health, attack, defense, items

    if current_path != "Le Noir":
        return

    print("You arrive on Floor 3.")
    current_location = "3F Landing"
    manager_defeated = False

    while True:
        while True:
            choice = input("Where will you go on Floor 3 (3F Landing, Boutique Du Rouge, 3F Manager Office): ").title().strip()
            if choice not in ("3F Landing", "Boutique Du Rouge", "3F Manager Office"):
                print("It seems you can't go there...")
                continue
            elif choice == current_location:
                print("Aren't you already there?")
                continue
            break

        current_location = choice
        if current_location == "3F Landing":
            print("You stand at the Floor 3 landing.")
        elif current_location == "Boutique Du Rouge":
            item_list = ["Boutique du Rouge Jacket", "Audiotape", "Crimson Brooch"]
            cost_list = [40, 60, 50]
            eyeballs, eyeballs_spent, item_got = shop(item_list, cost_list, eyeballs, eyeballs_spent)
            user_health, attack, defense, items = add_items(item_got, user_health, attack, defense, 2, 5)
        elif current_location == "3F Manager Office":
            if not manager_defeated:
                won = fight_loop("L'Inamovible", 75, 6, 4, battle_level=25, reward_eyeballs=150)
                if won:
                    manager_defeated = True
                    current_location == "Complete Floor 3"
                else: 
                    current_location = "3F Landing"
            else:
                print("The 3F Manager Office is quiet.")
        elif current_location == "Complete Floor 3":
            find_rank(eyeballs_spent)
            print("Floor 3 complete. Sadly your journey ends here.")
            break


def main():
    f1_done = floor_one("Le Noir", True)
    if f1_done:
        f2_done = floor_two("Le Noir", True)
        if f2_done:
            floor_three("Le Noir")
main()