import pygame, sys

pygame.init()

# Screen Info
pygame.display.set_caption("Pomodoro Tomodachi")
screen = pygame.display.set_mode((500,600))

def get_font(size):
    return pygame.font.Font("zerofour.TTF", size)

def set_clock():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        screen.fill((50, 50, 50))
        pygame.display.update()
set_clock()