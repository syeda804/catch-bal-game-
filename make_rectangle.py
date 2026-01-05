import pygame

pygame.init()

rect_img = pygame.Surface((70, 70))
rect_img.fill((255, 255, 255))  

pygame.image.save(rect_img, "rectangle.png")

pygame.quit()
