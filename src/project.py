import pygame, sys

pygame.init()

# Pygame Clock ---------------------------------------------------------
clock = pygame.time.Clock()
fps = 60

# Game State ------------------------------------------------------------
game_state = "menu"

# Screen Info -----------------------------------------------------------
pygame.display.set_caption("Pomodoro Tomodachi")
screen_w = 500
screen_h = 600
screen = pygame.display.set_mode((screen_w, screen_h))
# Font & Colors ---------------------------------------------------------
title_font = pygame.font.SysFont('Consolas', 35, bold=True)
btn_font = pygame.font.SysFont('Imperial', 50)
timer_font = pygame.font.SysFont('Consolas', 95, bold=True)
white = (255, 255, 255)
bright_blue = (40, 205, 230)
deep_blue = (21, 8, 38)

# Game Title ------------------------------------------------------------
game_title = title_font.render("Pomodoro Tomodachi", True, white)
game_title_rect = game_title.get_rect(midtop=(screen_w //2, 20))

objects = []
#----------------------------------------------------------------------
class Button():
    def __init__(self, x, y, width, height, buttonText='Button', onclickFunction=None, onePress=False):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.onclickFunction = onclickFunction
        self.onePress = onePress

        self.fillColors = {
            'normal': '#ffffff',
            'hover': '#28CDE6',
            'pressed': '#4104A4'
        }

        self.buttonSurface = pygame.Surface((self.width, self.height))
        self.buttonRect = pygame.Rect(self.x, self.y, self.width, self.height)

        self.buttonSurf = font.render(buttonText, True, (20, 20, 20))

        self.alreadyPressed = False

        objects.append(self)

    def process(self):
    
            mousePos = pygame.mouse.get_pos()
            
            self.buttonSurface.fill(self.fillColors['normal'])
            if self.buttonRect.collidepoint(mousePos):
                self.buttonSurface.fill(self.fillColors['hover'])
    
                if pygame.mouse.get_pressed(num_buttons=3)[0]:
                    self.buttonSurface.fill(self.fillColors['pressed'])
    
                    if self.onePress:
                        self.onclickFunction()
    
                    elif not self.alreadyPressed:
                        self.onclickFunction()
                        self.alreadyPressed = True
    
                else:
                    self.alreadyPressed = False
    
            self.buttonSurface.blit(self.buttonSurf, [
                self.buttonRect.width/2 - self.buttonSurf.get_rect().width/2,
                self.buttonRect.height/2 - self.buttonSurf.get_rect().height/2
            ])
            screen.blit(self.buttonSurface, self.buttonRect)

class Timer():
    def __init__(self, work_mins=30, break_mins=5):
        self.work_time = work_mins * 60
        self.break_time = break_mins * 60

        self.mode = "work"
        self.remaining_seconds = self.work_time
        self.running = False
        self.start_btn = None
        self.tick_event = pygame.USEREVENT + 1
        pygame.time.set_timer(self.tick_event, 1000)
#----------------------------------------------------------------------
def pomodoro():

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
        for object in objects:
            object.process()

        
        screen.blit(game_title, game_title_rect)
        pygame.display.flip()
        clock.tick(fps)
pomodoro()