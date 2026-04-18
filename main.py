import pygame

pygame.init()

width, height = 640, 480
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("My first game screen")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 128, 255)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
PURPLE = (160, 32, 240)

rect_width, rect_height = 100, 60
rect_x = (width - rect_width) // 2
rect_y = (height - rect_height) // 2
rectangle = pygame.Rect(rect_x, rect_y, rect_width, rect_height)

font = pygame.font.Font(None, 36)
text = font.render("Hello, here are some random shapes! ☝️", True, BLACK)
text_rect = text.get_rect(center=(width // 2, height // 2 + 100))

filled_circle_center = (150, 120)
outline_circle_center = (500, 120)

polygon_points = [(300, 50), (350, 100), (320, 150), (260, 150), (230, 100)]

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

    screen.fill(WHITE)

    # rectangle
    pygame.draw.rect(screen, BLUE, rectangle)

    # filled circle
    pygame.draw.circle(screen, RED, filled_circle_center, 40)

    # outline circle
    pygame.draw.circle(screen, GREEN, outline_circle_center, 40, 3)

    # polygon
    pygame.draw.polygon(screen, PURPLE, polygon_points)

    # text
    screen.blit(text, text_rect)



    pygame.display.update()