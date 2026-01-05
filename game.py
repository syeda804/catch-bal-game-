import pygame
import random

pygame.init()

width, height = 400, 300
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Catch The Ball")

circle_img = pygame.image.load("circle.png")
circle_img = pygame.transform.scale(circle_img, (30, 30))

rect_img = pygame.image.load("rectangle.png")
rect_img = pygame.transform.scale(rect_img, (70, 70))

background_img = pygame.image.load("background.png")
background_img = pygame.transform.scale(background_img, (width, height))

circle_x = random.randint(0, width)
circle_y = 0
circle_r = 20

rect_h = 70
rect_w = 70
rect_x = random.randint(0, width)
rect_y = height - rect_h

score = 0
missed = 0
open = True

while open:
    pygame.time.delay(30)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            open = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]:
        rect_x = (rect_x + 5) % width
    if keys[pygame.K_LEFT]:
        rect_x = (rect_x - 5) % width

    if (rect_y <= circle_y + circle_r <= height) and (rect_x <= circle_x <= rect_x + rect_w):
        score += 1
        circle_x = random.randint(0, width)
        circle_y = 0

    elif circle_y + circle_r >= height:
        missed += 1
        circle_x = random.randint(0, width)
        circle_y = 0

    circle_y = (circle_y + 5) % height

    screen.blit(background_img, (0, 0))
    screen.blit(circle_img, (circle_x, circle_y))
    screen.blit(rect_img, (rect_x, rect_y))

    pygame.display.update()

print("you missed =", missed)
print("your score =", score)

pygame.quit()
