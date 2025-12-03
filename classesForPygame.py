#IMPORTS
def select_classes():
    import random

    #GREETING
    print("Welcome Player!")

    #CLASS LISTING
    classes = ('Knight', 'Tank', 'Assassin', 'Reaper', 'Poisoner', 'Mage', 'Life Stealer', 'Normie (Hard Mode)', 'God (Easy Mode)')
    for index, cls in enumerate(classes):
        print(f"{index+1}: {cls}")

    #CLASS SELECT
    run_class = int(input("Which class would you like to play? "))
    selected_class = classes[run_class - 1]
    print(selected_class)

    #CLASS INFO
    KNIGHT_CLASS_INFO = {
        "Health": " 100",
        "Armor": " 25",
        "Mana": " 0",
        "Weapons": " Longsword",
        "Damage": " 15 dps"

    }
    if selected_class == 'Knight':
        print(KNIGHT_CLASS_INFO)

    TANK_CLASS_INFO = {
        "Health": " 150",
        "Armor": " 15",
        "Mana": " 0",
        "Weapons": " Hammer",
        "Damage": " 10 dps"

    }
    if selected_class == 'Tank':
        print(TANK_CLASS_INFO)

    ASSASSIN_CLASS_INFO = {
        "Health": " 75",
        "Armor": " 10",
        "Mana": " 0",
        "Weapons": " dagger",
        "Damage": " 10 dps or 25 when back-stabbing"

    }
    if selected_class == 'Assassin':
        print(ASSASSIN_CLASS_INFO)

    REAPER_CLASS_INFO = {
        "Health": " 100",
        "Armor": " 5",
        "Mana": " 0",
        "Weapons": " scythe",
        "Damage": " 10 dps or execute at 15% max HP"

    }
    if selected_class == 'Reaper':
        print(REAPER_CLASS_INFO)

    POISONER_CLASS_INFO = {
        "Health": " 75",
        "Armor": " 5",
        "Mana": " 0",
        "Weapons": " dagger",
        "Damage": " 2 tick damage/s for 5 seconds"

    }
    if selected_class == 'Poisoner':
        print(POISONER_CLASS_INFO)

    MAGE_CLASS_INFO = {
        "Health": " 150",
        "Armor": " 5",
        "Mana": " 100",
        "Weapons": " spell book",
        "Spells": " Fireball (offensive), Barrier (defensive), Gravity Slam (offensive/defensive)",
        "Damage": " 15 dps (Fireball), -15 incoming dps (Barrier), 20 dps (Gravity Slam)"

    }
    if selected_class == 'Mage':
        print(MAGE_CLASS_INFO)

    LIFESTEALER_CLASS_INFO = {
        "Health": " 200",
        "Armor": " 0",
        "Mana": " 100",
        "Weapons": " Fist",
        "Spells": " Draining Fist (Sustain)",
        "Damage": " 5 dps (Fist), 5-20 (aoe based lifesteal scaling on distance between enemy and player.)"

    }
    if selected_class == 'Life Stealer':
        print(LIFESTEALER_CLASS_INFO)

    NORMIE_CLASS_INFO = {
        "Health": " 50",
        "Armor": " 0",
        "Mana": " 0",
        "Weapons": " Shortsword",
        "Damage": " 5 dps"

    }
    if selected_class == 'Normie (Hard Mode)':
        print(NORMIE_CLASS_INFO)

    GOD_CLASS_INFO = {
        "Health": " 500",
        "Armor": " 0",
        "Mana": " 100",
        "Weapons": " spells",
        "Spells": " Smite (holy beam from the sky), bolt of light, holy blade",
        "Damage": " 50 (Smite), 100 (bolt of light), 50 (holy blade)"

    }
    if selected_class == 'God (Easy Mode)':
        print(GOD_CLASS_INFO)

    #ENEMY CLASS SELECT
    enemy_run_class = random.randint(1, len(classes))
    enemy_selected_class = classes[enemy_run_class - 1]
    while enemy_selected_class == selected_class:
        enemy_run_class = random.randint(1, len(classes))
        enemy_selected_class = classes[enemy_run_class - 1]
    print(enemy_selected_class)

    #ENEMY CLASS INFO
    KNIGHT_CLASS_INFO = {
        "Health": " 100",
        "Armor": " 25",
        "Mana": " 0",
        "Weapons": " Longsword",
        "Damage": " 15 dps"

    }
    if enemy_selected_class == 'Knight':
        print(KNIGHT_CLASS_INFO)

    TANK_CLASS_INFO = {
        "Health": " 150",
        "Armor": " 15",
        "Mana": " 0",
        "Weapons": " Hammer",
        "Damage": " 10 dps"

    }
    if enemy_selected_class == 'Tank':
        print(TANK_CLASS_INFO)

    ASSASSIN_CLASS_INFO = {
        "Health": " 75",
        "Armor": " 10",
        "Mana": " 0",
        "Weapons": " dagger",
        "Damage": " 10 dps or 25 when back-stabbing"

    }
    if enemy_selected_class == 'Assassin':
        print(ASSASSIN_CLASS_INFO)

    REAPER_CLASS_INFO = {
        "Health": " 100",
        "Armor": " 5",
        "Mana": " 0",
        "Weapons": " scythe",
        "Damage": " 10 dps or execute at 15% max HP"

    }
    if enemy_selected_class == 'Reaper':
        print(REAPER_CLASS_INFO)

    POISONER_CLASS_INFO = {
        "Health": " 75",
        "Armor": " 5",
        "Mana": " 0",
        "Weapons": " dagger",
        "Damage": " 2 tick damage/s for 5 seconds"

    }
    if enemy_selected_class == 'Poisoner':
        print(POISONER_CLASS_INFO)

    MAGE_CLASS_INFO = {
        "Health": " 150",
        "Armor": " 5",
        "Mana": " 100",
        "Weapons": " spell book",
        "Spells": " Fireball (offensive), Barrier (defensive), Gravity Slam (offensive/defensive)",
        "Damage": " 15 dps (Fireball), -15 incoming dps (Barrier), 20 dps (Gravity Slam)"

    }
    if enemy_selected_class == 'Mage':
        print(MAGE_CLASS_INFO)

    LIFESTEALER_CLASS_INFO = {
        "Health": " 200",
        "Armor": " 0",
        "Mana": " 100",
        "Weapons": " Fist",
        "Spells": " Draining Fist (Sustain)",
        "Damage": " 5 dps (Fist), 5-20 (aoe based lifesteal scaling on distance between enemy and player.)"

    }
    if enemy_selected_class == 'Life Stealer':
        print(LIFESTEALER_CLASS_INFO)

    NORMIE_CLASS_INFO = {
        "Health": " 50",
        "Armor": " 0",
        "Mana": " 0",
        "Weapons": " Shortsword",
        "Damage": " 5 dps"

    }
    if enemy_selected_class == 'Normie (Hard Mode)':
        print(NORMIE_CLASS_INFO)

    GOD_CLASS_INFO = {
        "Health": " 500",
        "Armor": " 0",
        "Mana": " 100",
        "Weapons": " spells",
        "Spells": " Smite (holy beam from the sky), bolt of light, holy blade",
        "Damage": " 50 (Smite), 100 (bolt of light), 50 (holy blade)"
    }

    if enemy_selected_class == 'God (Easy Mode)':
        print(GOD_CLASS_INFO)

    #RESOURCE REGEN
    max_mana = 100
    min_mana = 0
    regen_mana = 0
    spells_cost = 20
    spell_cast = False
    current_mana = 100
    if spell_cast == True:
        current_mana = max_mana - spells_cost
    else:
        regen_mana = current_mana + 5
    print(current_mana)

    return selected_class, enemy_selected_class

    #BASIC DISPLAY
    pygame.init()
    screen = pygame.display.set_mode((800, 450))
    clock = pygame.time.Clock()

    #FUNCTIONALITY
    while True:
        now = pygame.time.get_ticks()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()



    #DISPLAY AND TICKS
        pygame.display.flip()
        clock.tick(60)



