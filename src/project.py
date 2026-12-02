import pygame, sys

pygame.init()

# Screen Info
pygame.display.set_caption("Pomodoro Tomodachi")
screen = pygame.display.set_mode((500,600))

# ARROW BUTTONS
arrow_up = pygame.image.load('images/up_default.png').convert_alpha
arrow_up_click = pygame.image.load('images/up_click.png').convert_alpha
arrow_down = pygame.image.load('images/down_default.png').convert_alpha
arrow_down_click = pygame.image.load('images/down_click.png').convert_alpha

# HELLO, FUTURE ME. WE STOPPED HERE TO FIGURE OUT HOW TO GET THE BUTTONS WORKING.
# WE'RE STUCK BECAUSE get_width() ISN'T WORKING RIGHT. JUST STAY CALM.
# I AM NOT RESTARTING THIS CODE AGAIN, SO FIX IT!!!!!


# CLASS
class Button():
    def __init__(self, x, y, image, scale):
        width = image.get_width()
        height = image.get.height()
        self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def draw(self):
        screen.blit(self.image, (self.rect.x, self.rect.y))

# ARROW BUTTON INSTANCES
up_arrow = Button(150, 200, arrow_up, 20)
down_arrow = Button(250, 200, arrow_down, 20)

def get_font(size):
    return pygame.font.Font("zerofour.TTF", size)

def set_clock():
    while True:
        screen.fill((21, 8, 38))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        pygame.display.update()
set_clock()