import pygame, sys, random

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
timer_font = pygame.font.SysFont('Consolas', 150, bold=True)
white = (255, 255, 255)
bright_blue = (40, 205, 230)
deep_blue = (21, 8, 38)
pinkish = (254, 124, 130)
minty = (150, 226, 227)

# Game Title ------------------------------------------------------------
phrase = ["Get to work!", "Studying alone?", "Hey, study!", "Stay focused!", "Keep it up!"]
game_title = title_font.render(f"{random.choice(phrase)}", True, white)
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
            'normal': "#349cb4",
            'hover': '#28CDE6',
            'pressed': "#084050"
        }

        self.buttonSurface = pygame.Surface((self.width, self.height))
        self.buttonRect = pygame.Rect(self.x, self.y, self.width, self.height)

        self.buttonSurf = btn_font.render(buttonText, True, (20, 20, 20))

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

    def set_text(self, text):
        self.buttonSurf = btn_font.render(text, True, (20, 20, 20))

class Timer():
    def __init__(self, work_mins=30, break_mins=5):
        self.work_time = work_mins * 60
        self.break_time = break_mins * 60

        self.mode = "WORK"
        self.remaining_seconds = self.work_time
        self.running = False
        self.start_btn = None
        self.tick_event = pygame.USEREVENT + 1
        pygame.time.set_timer(self.tick_event, 1000)

    def link_start_button(self, btn):
        self.start_btn = btn

    def _sync_button_text(self):
        if self.start_btn:
            self.start_btn.set_text("Pause" if self.running else "Start")

    def toggle(self):
        if self.remaining_seconds > 0:
            self.running = not self.running
            self._sync_button_text()

    def reset(self):
        self.running = False
        self.remaining_seconds = self.work_time if self.mode == "WORK" else self.break_time
        self._sync_button_text()

    def switch_mode(self, auto_start=False):
        if self.mode == "WORK":
            self.mode = "BREAK"
            self.remaining_seconds = self.break_time
        else:
            self.mode = "WORK"
            self.remaining_seconds = self.work_time

        self.running = auto_start
        self._sync_button_text()

    def handle_event(self, event):
        if event.type == self.tick_event and self.running:
            if self.remaining_seconds > 0:
                self.remaining_seconds -= 1
            else:
                self.switch_mode(auto_start=True)

    def draw(self, surface):
        if self.mode == "WORK":
            mode_label = "FOCUS TIME"
            active_color = bright_blue
        else:
            mode_label = "BREAK TIME"
            active_color = bright_blue

        # FOR MODES
        mode_surf = title_font.render(mode_label, True, active_color)
        mode_rect = mode_surf.get_rect(center=(screen_w // 2, 130))
        surface.blit(mode_surf, mode_rect)

        # FOR TIMER
        minutes = self.remaining_seconds // 60
        seconds = self.remaining_seconds % 60
        time_string = f"{minutes:02d}:{seconds:02d}"

        timer_surf = timer_font.render(time_string, True, pinkish)
        timer_rect = timer_surf.get_rect(center=(screen_w // 2, 240))
        surface.blit(timer_surf, timer_rect)
# Initialize Timer---------------------------------------------------------------------
timer = Timer(work_mins=30, break_mins=5)

start_btn = Button(70, 390, 160, 65, "Start", timer.toggle)
reset_btn = Button(270, 390, 160, 65, "Reset", timer.reset)
skip_btn = Button(145, 475, 210, 55, "Mode", lambda: timer.switch_mode(auto_start=False))

timer.link_start_button(start_btn)
#-------------------------------------------------------------------------
def pomodoro():

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            timer.handle_event(event)
        screen.fill(deep_blue)

        timer.draw(screen)
        for object in objects:
            object.process()

        screen.blit(game_title, game_title_rect)
        pygame.display.flip()
        clock.tick(fps)
pomodoro()