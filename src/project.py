import pygame, sys

pygame.init()
fps = 60
clock = pygame.time.Clock()

# Screen Info
pygame.display.set_caption("Pomodoro Tomodachi")
screen = pygame.display.set_mode((500,600))

def get_font(size):
    return pygame.font.Font("zerofour.TTF", size)
#----------------------------------------------------------------------
class Button():
    def __init__(self, x, y, width, height, buttonText='Button', onclickFunction=None, onePress=False):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.onclickFunction = onclickFunction
        self.onePress = onePress
        self.alreadyPressed = False

        self.fillColors = {
            'normal' = '#ffffff',
            'hover' = '#28CDE6',
            'pressed' = '#4104A4'
        }

#----------------------------------------------------------------------


def set_clock():
    while True:
        screen.fill((21, 8, 38))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        pygame.display.update()
set_clock()