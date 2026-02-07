import pygame
import sys
import os

# STARTING THE GAME 
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Kobus Level 1 — Base Build of Die Dief")

# COLORS
WHITE = (255, 255, 255)

# LOADING ASSETS 
BASE_DIR = os.path.dirname(__file__)
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

background = pygame.image.load(os.path.join(ASSETS_DIR, "Background.png"))
background = pygame.transform.scale(background, (800, 600))

player = pygame.image.load(os.path.join(ASSETS_DIR, "Peter1.png")).convert_alpha()
player = pygame.transform.scale(player, (32, 32))

pygame.mixer.music.load(os.path.join(ASSETS_DIR, "a-video-game-248444.mp3"))
pygame.mixer.music.play(-1)

# STARTING THE PLAYER  
player_x, player_y = 400, 300
speed = 3

# MAIN
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # PLAYER Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= speed
    if keys[pygame.K_RIGHT]:
        player_x += speed
    if keys[pygame.K_UP]:
        player_y -= speed
    if keys[pygame.K_DOWN]:
        player_y += speed

    # Drawing Screen
    screen.blit(background, (0, 0))
    screen.blit(player, (player_x, player_y))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
