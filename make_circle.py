import pygame

pygame.init()

size = 30
circle_img = pygame.Surface((size, size), pygame.SRCALPHA)


pygame.draw.circle(
    circle_img,
    (255, 0, 0),      
    (size // 2, size // 2),
    size // 2
)

pygame.image.save(circle_img, "circle.png")

pygame.quit()
