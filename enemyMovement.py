import random
import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800, 450))
pygame.display.set_caption("NPC Walk & Bump")
clock = pygame.time.Clock()

# ---------- Fonts ----------
font_sm  = pygame.font.SysFont(None, 24)
font_md  = pygame.font.SysFont(None, 32)
font_big = pygame.font.SysFont(None, 64)

# ---------- World / physics ----------
GROUND_Y = 300            # Player/enemy top when standing on ground
GRAVITY  = 0.6
JUMP_V   = 10

# ---------- Player ----------
player = pygame.Rect(250, GROUND_Y, 48, 64)
vx = 0.0
vy = 0.0
speed = 4.0
facing = 1  # 1 = right, -1 = left

# ---------- Enemy ----------
enemy = pygame.Rect(450, GROUND_Y, 48, 64)

# Enemy AI parameters (easy to tweak)
ENEMY_PATROL_SPEED     = 2.0
ENEMY_CHASE_SPEED      = 3.5
ENEMY_IDLE_CHANCE      = 0.25
ENEMY_MIN_STATE_FRAMES = 30
ENEMY_MAX_STATE_FRAMES = 180
ENEMY_CHASE_DISTANCE   = 200
ENEMY_ZONE_MIN_X       = 100
ENEMY_ZONE_MAX_X       = 700
ENEMY_BUMP_KNOCKBACK   = 6        # pixels to separate on collision
ENEMY_BUMP_COOLDOWN    = 20       # frames to avoid flip-flop when touching

enemy_state         = "patrol"     # "patrol", "idle", "chase"
enemy_state_timer   = random.randint(ENEMY_MIN_STATE_FRAMES, ENEMY_MAX_STATE_FRAMES)
enemy_direction     = random.choice([-1, 1])
enemy_bump_cooldown = 0

# ---------- Helpers ----------
def on_ground(rect: pygame.Rect) -> bool:
    return rect.top >= GROUND_Y

def confine_to_zone(rect: pygame.Rect, min_x: int, max_x: int):
    if rect.centerx < min_x:
        rect.centerx = min_x
    elif rect.centerx > max_x:
        rect.centerx = max_x

def resolve_player_enemy_bump(player: pygame.Rect, enemy: pygame.Rect):
    """If player and enemy overlap, flip enemy and separate slightly."""
    global enemy_direction, enemy_state, enemy_state_timer, enemy_bump_cooldown

    if not player.colliderect(enemy):
        return

    # Determine overlap direction (who is to the left/right)
    overlap_left = player.centerx <= enemy.centerx

    # Flip enemy away from the player
    if overlap_left:
        enemy_direction = 1
        enemy.left = player.right + 1
    else:
        enemy_direction = -1
        enemy.right = player.left - 1

    # Small knockback so they don't "stick"
    if overlap_left:
        enemy.move_ip(ENEMY_BUMP_KNOCKBACK, 0)
    else:
        enemy.move_ip(-ENEMY_BUMP_KNOCKBACK, 0)

    # Force patrol for a bit after bump so it clearly runs away
    enemy_state = "patrol"
    enemy_state_timer = random.randint(ENEMY_MIN_STATE_FRAMES, ENEMY_MAX_STATE_FRAMES)
    enemy_bump_cooldown = ENEMY_BUMP_COOLDOWN

# ---------- Main loop ----------
running = True
while running:
    dt = clock.tick(60) / 1000.0  # seconds per frame, if needed
    # --- Events ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- Input ---
    keys = pygame.key.get_pressed()
    vx = 0
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        vx = -speed
        facing = -1
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        vx = speed
        facing = 1

    # Jump (simple, only if on ground)
    if (keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]) and on_ground(player):
        vy = -JUMP_V

    # --- Player physics ---
    # Apply gravity
    if not on_ground(player):
        vy += GRAVITY
    # Move horizontally then vertically
    player.x += int(vx)
    player.y += int(vy)

    # Clamp to ground
    if player.top > GROUND_Y:
        player.top = GROUND_Y
        vy = 0

    # Keep player on screen
    if player.left < 0:
        player.left = 0
    if player.right > screen.get_width():
        player.right = screen.get_width()

    # --- Enemy AI ---
    # Timers
    enemy_state_timer -= 1
    if enemy_bump_cooldown > 0:
        enemy_bump_cooldown -= 1

    # Decide next state when timer runs out (unless on cooldown bumping)
    if enemy_state_timer <= 0:
        dist_to_player = abs(player.centerx - enemy.centerx)
        if dist_to_player <= ENEMY_CHASE_DISTANCE and enemy_bump_cooldown == 0:
            enemy_state = "chase"
            enemy_state_timer = random.randint(ENEMY_MIN_STATE_FRAMES, ENEMY_MAX_STATE_FRAMES)
        else:
            # Randomly idle or patrol
            if random.random() < ENEMY_IDLE_CHANCE:
                enemy_state = "idle"
                enemy_state_timer = random.randint(30, 90)
            else:
                enemy_state = "patrol"
                enemy_state_timer = random.randint(ENEMY_MIN_STATE_FRAMES, ENEMY_MAX_STATE_FRAMES)
                # 50% chance to flip direction at state start
                if random.random() < 0.5:
                    enemy_direction *= -1

    # Apply state movement
    if enemy_state == "idle":
        enemy_vx_current = 0
    elif enemy_state == "patrol":
        enemy_vx_current = ENEMY_PATROL_SPEED * enemy_direction
    elif enemy_state == "chase":
        # Move toward player (unless in bump cooldown)
        if enemy_bump_cooldown == 0:
            if player.centerx < enemy.centerx:
                enemy_vx_current = -ENEMY_CHASE_SPEED
                enemy_direction = -1
            else:
                enemy_vx_current = ENEMY_CHASE_SPEED
                enemy_direction = 1
        else:
            # While cooling down from a bump, continue in that direction
            enemy_vx_current = ENEMY_PATROL_SPEED * enemy_direction
    else:
        enemy_vx_current = 0

    # Move enemy horizontally
    enemy.x += int(enemy_vx_current)

    # Keep enemy in patrol zone and bounce at edges
    if enemy.centerx < ENEMY_ZONE_MIN_X:
        enemy.centerx = ENEMY_ZONE_MIN_X
        enemy_direction = 1
        enemy_state = "patrol"
        enemy_state_timer = random.randint(ENEMY_MIN_STATE_FRAMES, ENEMY_MAX_STATE_FRAMES)
    elif enemy.centerx > ENEMY_ZONE_MAX_X:
        enemy.centerx = ENEMY_ZONE_MAX_X
        enemy_direction = -1
        enemy_state = "patrol"
        enemy_state_timer = random.randint(ENEMY_MIN_STATE_FRAMES, ENEMY_MAX_STATE_FRAMES)

    # Keep enemy on ground
    enemy.top = GROUND_Y

    # --- Handle bumping into player (enemy turns around & moves away) ---
    resolve_player_enemy_bump(player, enemy)

    # --- Draw ---
    screen.fill((20, 20, 28))
    # Ground line
    pygame.draw.line(screen, (80, 80, 90), (0, GROUND_Y + 64), (800, GROUND_Y + 64), 4)

    # Player (blue)
    pygame.draw.rect(screen, (60, 160, 255), player)

    # Enemy (orange)
    pygame.draw.rect(screen, (255, 140, 40), enemy)

    # UI text
    info1 = font_sm.render(f"Enemy: {enemy_state} dir={enemy_direction}", True, (230, 230, 230))
    info2 = font_sm.render("Arrows/A-D to move, Space/W/Up to jump", True, (200, 200, 200))
    info3 = font_sm.render("Enemy turns around on contact with player", True, (200, 200, 200))
    screen.blit(info1, (10, 10))
    screen.blit(info2, (10, 32))
    screen.blit(info3, (10, 54))

    pygame.display.flip()

pygame.quit()
sys.exit()
