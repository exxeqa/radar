import pygame
import math
import time
import random

pygame.init()

screen = pygame.display.set_mode((1400, 1400))

x, y = 700, 700
angle = 0

aim = pygame.image.load("aim1r.png").convert_alpha()
aim = pygame.transform.scale(aim, (150, 150))

en = pygame.image.load("env1.png").convert_alpha()
en = pygame.transform.scale(en, (50, 50))

running = True

GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

center_x = 700
center_y = 700
radius = 250
move_speed = 3

x_e = random.randint(x - 200, x + 200)
y_e = random.randint(y - 200, y + 200)

import math

def create_enemy():
    global x_e, y_e

    new_x = x_e + random.randint(-move_speed, move_speed)
    new_y = y_e + random.randint(-move_speed, move_speed)

    distance = math.sqrt(
        (new_x - center_x) ** 2 +
        (new_y - center_y) ** 2
    )

    if distance < radius:
        x_e = new_x
        y_e = new_y

    en_rect = en.get_rect(center=(x_e, y_e))
    screen.blit(en, en_rect)

    aim_rect = aim.get_rect(center=en_rect.center)
    screen.blit(aim, aim_rect)

def update():
    pygame.display.flip()
    screen.fill((0, 0, 0))

def radar():
    global angle
    pygame.draw.circle(screen, (255, 255, 255), (x, y), 10, 0)

    pygame.draw.circle(screen, (0, 255, 0), (x, y), 300, 2)

    end_x = x + math.cos(math.radians(angle)) * 300
    end_y = y + math.sin(math.radians(angle)) * 300

    pygame.draw.line(screen, (0, 255, 0), (x, y), (end_x, end_y), 2)

    end_x = x + math.cos(math.radians(angle - 110)) * 300
    end_y = y + math.sin(math.radians(angle - 110)) * 300

    pygame.draw.line(screen, (0, 255, 0), (x, y), (end_x, end_y), 2)

    angle += 1

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    radar()
    create_enemy()
    update()

    time.sleep(0.01)

pygame.quit()