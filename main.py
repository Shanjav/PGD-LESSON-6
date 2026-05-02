import pygame
from time import *

pygame.init()

screen = pygame.display.set_mode((500,500))
bg = pygame.image.load("space.png")
overlay = pygame.image.load("rocket.png")
overlay_x = 100
overlay_y = 10
keys = [False, False, False, False]

while overlay_y < 400:
    screen.blit(bg,(0,0))
    screen.blit(overlay,(overlay_x, overlay_y))
    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                keys[0]=True
            if event.key ==pygame.K_a:
                keys[1]=True
            if event.key == pygame.K_s:
                keys[2]=True
            if event.key == pygame.K_d:
                keys[3]=True
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_w:
                keys[0]=False
            if event.key ==pygame.K_a:
                keys[1]=False
            if event.key == pygame.K_s:
                keys[2]=False
            if event.key == pygame.K_d:
                keys[3]=False
    
    if keys[0]: #up
        if overlay_y> 0:
            overlay_y -=7
    if keys[2]: #down
        if overlay_y<400:
            overlay_y +=7
    if keys[1]: #left
        if overlay_x > 0:
            overlay_x -=7
    if keys[3]: #right
        if overlay_x < 400:
            overlay_x +=7
    
    overlay_y +=5
    sleep(0.05)

print("GAME OVER, HAHA")
