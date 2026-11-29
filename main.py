import random
import os
import time
import tfxts as fx

FRAME_DELTA = 1 / 30
RED = '\033[31m' # colors & formatting
GREEN = '\033[32m'
BOLD = '\033[1m'
RESET = '\033[0m'

gameState = ""
playerClass = "" # hunter, medic, engineer, warlock, witch, etc
health = 100.0
concentration = 100
cooldowns = 1
Damage = 10
attackArea = ""
ArmorRate = 1 # 0 is complete negation & 1 is no armor
inventory = []
Days = []
day = 0
totalDay = 0

eHealth = 0
eAttack = 0
eSkill = 0
eBerzerk = 0
eBerzerking = False

# system variables
def clearsThis():
    os.system('cls' if os.name == 'nt' else 'clear')
def wait(s):
    time.sleep(s*cooldowns)

# world functions
def worldInit():
    global Days, day, totalDay
    for i in range(0, 365):
        Days.append(random.randint(1, 3))
    day = 0
    # add more world stuff soon
def findLoot(type):
    global inventory
    if type == 1: # add more loot types later or smth
        inventory.append("Health Potion")
        if random.randint(1, 2) == 2:
            inventory.append("Health Mega-Potion")
    elif type == 2:
        inventory.append("Ammo")
    elif type == 3:
        inventory.append("Armor")
    elif type == 4:
        inventory.append("Weapon")
    else:
        pass

# player functions
def AttackPlayer(dmg):
    global health
    health -= dmg * ArmorRate
def AttackEnemy(dmg, area):
    global eHealth, eSkill
    if area == "head":
        eHealth -= dmg * 3
    elif area == "body":
        eHealth -= dmg
    elif area == "arms":
        eHealth -= dmg
        eSkill -= random.randint(1, 7) + dmg / 2

# enemy functions
def enemyInit(lvl, skill):
    global eHealth, eAttack, eBerzerk, eBerzerking, eSkill
    eHealth = 75 + ((lvl - 1) * 5)
    eSkill = skill
    eAttack = 5 + 2 * skill
    eBerzerk = 0
    eBerzerking = False
def enemyThink():
    global eHealth, eAttack, eBerzerk, eBerzerking, eSkill
    if eHealth <= 20: # instant berzerk
        eBerzerking = True
        print("The enemy has berzerked! (1.5x Incoming Damage Multiplier)")
    elif eBerzerk >= 100:
        eBerzerking = True
        print("The enemy has berzerked! (1.5x Incoming Damage Multiplier)")


    if eBerzerking: # always attack
        AttackPlayer(eAttack * 1.5)
        print(f"The enemy has attacked you for {eAttack * 1.5} DMG! (Your health: {health})")
    elif random.randint(1, 100) <= eSkill: # is it skilled enough to attack again?
        AttackPlayer(eAttack)
        print(f"The enemy has attacked you for {eAttack} DMG! (Your health: {health})")
    else:
        print("The enemy isn't skilled enough to attack so soon again! (No damage taken)")

# pre game setup
worldInit()
enemyInit(1, 10)

fx.render("mone")
fx.render("mtwo")
fx.render("mthr")
fx.render("mfur")
fx.render("mfiv")
fx.render("msix")

gameState = input("Start vats? (y/n/m/x):\n> ")

if gameState == "R":
    for i in range(1000):
        print(f"{RED}{BOLD}{i}{RESET}")
        wait(FRAME_DELTA/2)

if gameState == "m":
    cooldowns = 0
    gameState = "in"
elif gameState == "x":
    gameState = "out"
elif gameState == "y":
    gameState = "in"
else:
    gameState = "out"

clearsThis()
while gameState != "out":
    while gameState == "in":
        print(f"Health: {health}\nConcentration: {concentration}")
        action = input("1. Attack\n2. Heal\n3. Reload\n4. Exit\n\n> ")
        if action == "1": # attack
            attackArea = input("\n   1. Head (-25 Concentration)\n   2. Body (-0 Consentration)\n   3. Arms (-10 Concentration)\n\n   > ")
            # the vats part of the game ^^^
            if attackArea == "1" and concentration >= 25:
                attackArea = "head"
            elif attackArea == "2":
                attackArea = "body"
            elif attackArea == "3" and concentration >= 10:
                attackArea = "arms"
            else:
                attackArea = "body"
            AttackEnemy(Damage, attackArea)
        elif action == "2":
            pass
        elif action == "3":
            pass
        elif action == "4":
            gameState = "out"
            print("come back again...")
        print("Enemy Data:")
        print(f"[+]: {eHealth}\nChances of berzerking: {eBerzerk}%")
        wait(0.5)
        enemyThink()
        input("Press enter to continue...")
        clearsThis()
        wait(1)