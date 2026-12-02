import pygame

pygame.init()

# Screen Info
pygame.display.set_caption("Pomodoro Tomodachi")
screen = pygame.display.set_mode((500, 600))

black = (0, 0, 0)
white = (255, 255, 255)



# font = pygame.font.SysFont("assets/zerofour.TTF", 120) <--- FIX THIS THING

#def pomodoro():
    #while True:
        #for event in pygame.event.get():
            #if event.type == pygame.QUIT:
                #pygame.quit()

def set_clock():
    while True:
        screen.fill(black)
        set_mouse = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()