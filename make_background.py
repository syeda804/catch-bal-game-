import pygame

pygame.init()

width, height = 400, 300
bg_img = pygame.Surface((width, height))
bg_img.fill((135, 206, 235)) 

pygame.image.save(bg_img, "background.png")

pygame.quit()
