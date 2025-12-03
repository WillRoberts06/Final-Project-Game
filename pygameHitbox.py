from startMenu import start_menu
start_menu()
# *USED AI FOR SECTION BELOW*
from classesForPygame import select_classes
# RUNNING CLASS SELECT BEFORE GAME
player_class, enemy_class = select_classes()
print(f"\nStarting game with {player_class} vs {enemy_class}!\n")

import pygame
from pygame import mixer
import sys
import random
from mutagen.mp3 import MP3

pygame.init()
screen = pygame.display.set_mode((800, 450))
clock = pygame.time.Clock()

# Font Setup
font_sm = pygame.font.SysFont(None, 24)
font_md = pygame.font.SysFont(None, 32, italic=True)
font_lg = pygame.font.SysFont(None, 64, bold=True)

# Statistics
player_sword_hits = 0
player_shot_hits = 0

#color_pallet
enemy_color = (234, 28, 112)
player_color = (14, 230, 165)
laser_red = (252, 47, 47)
sword_color = (232, 225, 225)
enemy_hit = (186, 27, 27)
background_color = (127, 127, 128)
ground_color =  (41, 120, 41)
dirt_color =  (79, 60, 26)

# world / physics engine
GROUND_Y = 300
GRAVITY = 0.6
JUMP_V = 10
JUMP_CLEARANCE = 40

# Game Actors
player = pygame.Rect(250, GROUND_Y, 48, 64)
enemy = pygame.Rect(450, GROUND_Y, 48, 64)
ground = pygame.Rect(0, 365, 1000, 100)
dirt_ground = pygame.Rect(0, 385, 1000, 150)
vx = 0
vy = 0
speed = 4
facing = 1  # if facing = 1, facing right: if facing = -1, facing left
ENEMY_MAX_HP = 100
enemy_hp = ENEMY_MAX_HP
enemy_alive = True
HIT_MS = 400
enemy_hit_until = 0
hit_registered_this_attack = False
PLAYER_MAX_HP = 100
player_hp = PLAYER_MAX_HP
player_alive = True
# Attack Definitions
attack_active = False
attack_timer = 0
#ATTACK_MS = 400
killed_messages = ('DEAD', 'TOAST', 'RIP', 'GONZO', 'COOKED', 'UNALIVED', 'OOF')
killed_message = random.choice(killed_messages)
SOUND_EFFECTS = {
    "background_music": "resources/sound/random-boss-fight-music-65460.mp3",
    "sword_clashing_effect": "resources/sound/sword-clashhit-393837.mp3",
    "lazer_blast_sound": "resources/sound/lazer-gun-432285.mp3",
    "sword_miss_sound": "resources/sound/clean-fast-swooshaiff-14784.mp3",
    "enemy_hurt_sound": "resources/sound/pain-noises-98469.mp3",
    "game_win_effect": "resources/sound/game-level-complete-143022.mp3",
    "enemy_death_sound": "resources/sound/male-death-sound-128357.mp3",
    "enemy_laughing": "resources/sound/evil-laughing-423669.mp3"
}

# Enemy Motion Variables
AGGRESION_TOGGLE = True
AGGRESSION_INCREMENT = 0.1
ENEMY_START_SPEED = 1
enemy_speed = ENEMY_START_SPEED
enemy_direction = 1
SPAWN_LOCATION_X = enemy.x
MAX_ENEMY_LEFT = SPAWN_LOCATION_X - 100
MAX_ENEMY_RIGHT = SPAWN_LOCATION_X + 100
enemy_barrier_right = random.randint(enemy.x, enemy.x + 100)
enemy_barrier_left = random.randint(enemy.x - 100, enemy.x)

# sword hit
mixer.music.load(SOUND_EFFECTS["sword_clashing_effect"])
sound = MP3(SOUND_EFFECTS["sword_clashing_effect"])
# sword miss
#mixer.music.load(SOUND_EFFECTS["sword_miss_sound"])
#sound = MP3(SOUND_EFFECTS["sword_miss_sound"])
# Sword Attack
SWORD_DAMAGE = 10
SWORD_COOLDOWN_MS = round(sound.info.length * 1000) + 5

mixer.music.load(SOUND_EFFECTS["lazer_blast_sound"])
sound = MP3(SOUND_EFFECTS["lazer_blast_sound"])
# Shot Attack
SHOT_DAMAGE = 5
SHOT_SPEED = 10
SHOT_SIZE = (10, 6)
SHOT_COOLDOWN_MS = round(sound.info.length * 1000) + 5
last_shot_time = -9999
shots = []

print(SWORD_COOLDOWN_MS, SHOT_COOLDOWN_MS)
channel = pygame.mixer.Channel(0)
SOUND_END = -1
def play_sound_file(sound_effect, loop=0):
    print(f"Request to play {sound_effect}")
    if loop == 0:
        pygame.mixer.Sound(SOUND_EFFECTS[sound_effect]).play()
    else:
        pygame.mixer.Sound(SOUND_EFFECTS[sound_effect]).play(loops=-1)
#    threading.Thread(target=playsound, args=(SOUND_EFFECTS[sound_effect],)).start()

def rects_collide(rect1, rect2):
    return rect1.right > rect2.left and rect1.left < rect2.right and rect1.bottom > rect2.top and rect1.top < rect2.bottom

def draw_bar(surf, x, y, w, h, value, max_value, label, fg, bg, frame=(60,60,60), draw_text=True):
    pygame.draw.rect(surf, frame, (x-1, y-1, w+2, h+2), 1)
    pygame.draw.rect(surf, bg, (x, y, w, h))
    ratio = 0 if max_value <= 0 else max(0.0, min(1.0, value / max_value))
    fill_w = int(w * ratio)
    if fill_w > 0:
        pygame.draw.rect(surf, fg, (x, y, fill_w, h))
    txt = f"{label}: {value}/{max_value}" if max_value > 0 else f"{label}: {value}"
    ft = font_sm.render(txt, True, (220,220,220))
    if draw_text:
        surf.blit(ft, (x, y - ft.get_height() - 2))

#play_sound_file("resources/sound/random-boss-fight-music-65460.mp3")
play_sound_file("background_music", -1)
#play_sound_file("lazer_blast_sound")
while True:
    now = pygame.time.get_ticks()

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if e.type == SOUND_END:
            SOUND_END = -1
            if enemy_alive == False:
                #pygame.time.wait(250)
                #play_sound_file("enemy_laughing")
                #print("Laughing noise")
                pygame.time.wait(550)
                play_sound_file("game_win_effect")
                print("enemy loss")
        if e.type == pygame.KEYDOWN:
            # Start sword attack
            if e.key == pygame.K_SPACE and enemy_alive:
                if now - attack_timer >= SWORD_COOLDOWN_MS:
                    attack_active = True
                    attack_timer = now
                    hit_registered_this_attack = False


            # Jump (only if on ground)
            if e.key == pygame.K_UP:
                if player.y >= GROUND_Y:
                    vy = -JUMP_V
            # Start shot attack
            if e.key == pygame.K_s and enemy_alive:
                if now - last_shot_time >= SHOT_COOLDOWN_MS:
                    last_shot_time = now
                    if facing == 1:
                        sx = player.right
                    else:
                        sx = player.left - SHOT_SIZE[0]
                    sy = player.centery - SHOT_SIZE[1]//2
                    shot_rect = pygame.Rect(sx, sy, *SHOT_SIZE)
                    shot_vx = SHOT_SPEED if facing == 1 else -SHOT_SPEED
                    shots.append({"rect": shot_rect, "vx": shot_vx})
                    play_sound_file("lazer_blast_sound")



            #if e.key == pygame.K_f:
            #    player_hp = 0
            #    player_alive = False
            #    play_sound_file("enemy_laughing")


    # derive our movement from current key presses
    keys = pygame.key.get_pressed()
    vx = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * speed
    if vx != 0:
        facing = 1 if vx > 0 else -1

    # Respawn our enemy character
    respawn = keys[pygame.K_RETURN]
    if respawn and enemy_hp <= 0:
        enemy_hp = ENEMY_MAX_HP
        enemy_alive = True
        play_sound_file("background_music", -1)
        enemy_speed = ENEMY_START_SPEED

    # integrate movement of character (horizontal)
    player.x += vx

    # Block running through the enemy, but allow jump over
    if enemy_alive and player.colliderect(enemy):
#        if player.bottom <= enemy.top + JUMP_CLEARANCE:
#            pass
        if player.bottom > enemy.top + JUMP_CLEARANCE:
            if facing > 0:
                player.right = enemy.left
            elif facing < 0:
                player.left = enemy.right

    # vertical physics (gravity & jump)
    vy += GRAVITY
    player.y += vy
    if player.y > GROUND_Y:
        player.y = GROUND_Y
        vy = 0

    # end sword attack
    if attack_active and now - attack_timer > SWORD_COOLDOWN_MS:
        attack_active = False


    ## Sword Hitbox
    hitbox = None
    if attack_active and enemy_alive:
        if facing > 0:
            hitbox = pygame.Rect(player.right, player.y + 8, 60, 24)
        else:
            hitbox = pygame.Rect(player.left - 60, player.y + 8, 60, 24)

        if not hit_registered_this_attack:
            if rects_collide(hitbox, enemy) and not hit_registered_this_attack:
                hit_registered_this_attack = True
                enemy_hp = max(0, enemy_hp - SWORD_DAMAGE)
                player_sword_hits += 1
                if AGGRESION_TOGGLE:
                    enemy_speed += AGGRESSION_INCREMENT
                enemy_hit_until = now + SWORD_COOLDOWN_MS
                play_sound_file("sword_clashing_effect")
                play_sound_file("enemy_hurt_sound")
                if enemy_hp == 0:
                    enemy_alive = False
                    SOUND_END = pygame.USEREVENT + 1
                    channel.set_endevent(SOUND_END)
                    channel.play(pygame.mixer.Sound(SOUND_EFFECTS["enemy_death_sound"]))
                    #channel.play(pygame.mixer.Sound(SOUND_EFFECTS["enemy_laughing"]))
                    #print("Laughing noise")
                    #play_sound_file("enemy_death_sound")
                    #play_sound_file("game_win_effect")
            else:
                hit_registered_this_attack = True
                play_sound_file("sword_miss_sound")

    ## Shot Hitbox
    if shots and enemy_alive:

        survived_shots = []
        for shot in shots:
            shot["rect"].x += shot["vx"]
            # off-screen? remove the shot
            if shot["rect"].right < 0 or shot["rect"].left > screen.get_width():
                continue
            # Does it hit the enemy?
            if shot["rect"].colliderect(enemy):
                enemy_hp = max(0, enemy_hp - SHOT_DAMAGE)
                player_shot_hits += 1
                if AGGRESION_TOGGLE:
                    enemy_speed += AGGRESSION_INCREMENT / 2
                enemy_hit_until = now + SHOT_COOLDOWN_MS
                play_sound_file("enemy_hurt_sound")
                if enemy_hp == 0:
                    enemy_alive = False
                    SOUND_END = pygame.USEREVENT + 1
                    channel.set_endevent(SOUND_END)
                    channel.play(pygame.mixer.Sound(SOUND_EFFECTS["enemy_death_sound"]))
                    #play_sound_file("enemy_death_sound")
                    #play_sound_file("game_win_effect")
                continue
            survived_shots.append(shot)
        shots = survived_shots
    else:
        survived_shots = []
        for shot in shots:
            shot["rect"].x += shot["vx"]
            if shot["rect"].right >= 0 and shot["rect"].left <= screen.get_width():
                survived_shots.append(shot)
        shots = survived_shots

    # Enemy Motion
    if enemy_alive:
        enemy.x += enemy_speed * enemy_direction
    if enemy.x >= enemy_barrier_right:
        enemy_direction *= -1
        enemy_barrier_left = random.randint(SPAWN_LOCATION_X - 100, SPAWN_LOCATION_X)
    elif enemy.x <= enemy_barrier_left:
        enemy_direction *= -1
        enemy_barrier_right = random.randint(SPAWN_LOCATION_X, SPAWN_LOCATION_X + 100)

    # draw playing board
    screen.fill(background_color)
    pygame.draw.rect(screen, ground_color, ground)
    pygame.draw.rect(screen, dirt_color, dirt_ground)
    pygame.draw.rect(screen, player_color, player)

    if enemy_alive:
        draw_bar(screen, enemy.x - 2, enemy.y - 20, 52, 10, enemy_hp, ENEMY_MAX_HP, "Enemy HP", (186, 27, 27),
                 (30, 30, 30), draw_text=False)
        being_hit = now < enemy_hit_until
        new_enemy_color = enemy_hit if being_hit else enemy_color
        pygame.draw.rect(screen, new_enemy_color, enemy)
    else:
        ko_text = font_md.render(killed_message, True, (255, 220, 220))
        screen.blit(ko_text, (enemy.centerx - ko_text.get_width()//2, enemy.y - 26))

    if hitbox:
        pygame.draw.rect(screen, sword_color, hitbox)


    for shot in shots:
        pygame.draw.rect(screen, laser_red, shot["rect"])

    # Draw Player Stats
    draw_bar(screen, 16, 16, 220, 14, enemy_hp, ENEMY_MAX_HP, "Enemy HP", (186,27,27),(30,30,30))
    txt1 = font_sm.render(f"Sword Hits: {player_sword_hits}", True, (220, 220, 220))
    txt2 = font_sm.render(f"Shots Landed: {player_shot_hits}", True, (220, 220, 220))
    screen.blit(txt1, (16, 46))
    screen.blit(txt2, (16, 66))

    # Draw HIT! while the enemy is in the hit window
    if now < enemy_hit_until:
        text = font_lg.render("HIT!", True, (255, 255, 0))
        shadow = font_lg.render("HIT!", True, (0, 0, 0))
        cx = enemy.centerx
        screen.blit(shadow, (cx - text.get_width()//2 + 2, enemy.top - 70 + 2))
        screen.blit(text,   (cx - text.get_width()//2,     enemy.top - 70))


    pygame.display.flip()
    clock.tick(60)
