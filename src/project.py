import pygame, sys

pygame.init()

# Screen Info
pygame.display.set_caption("Pomodoro Tomodachi")
screen = pygame.display.set_mode((500, 600))

black = (0, 0, 0)
white = (255, 255, 255)

def game_text(size):
    pygame.font.Font('zerofour.TTF', size)

#def pomodoro():
    #while True:
        #for event in pygame.event.get():
            #if event.type == pygame.QUIT:
                #pygame.quit()

def set_clock():
    while True:
        screen.fill(black)
        set_mouse = pygame.mouse.get_pos()

        instructions = font



        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()