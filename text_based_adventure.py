#Santiago Pineda, Text based adventure
# File "p:\SP-CP1Projects\SP-CP1Projects-13\grand_magasin_sisyphe.py", line 4
    #print("Hello world"
        # ^
#LogicError: Did you really think you could do that? 
import random
import time 
level, eyeballs, eyeballs_spent, preservation, pulsation, enemy_perservation, enemy_pulsation = 0
rank = ""
items = []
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

