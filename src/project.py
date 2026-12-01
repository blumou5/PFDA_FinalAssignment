import pygame

# class Button():
    

def countdown_timer():
    # Clock & Screen
    clock = pygame.time.Clock()
    width = 500
    height = 600
    placeholder_time = 20
    pygame.time.set_timer(pygame.USEREVENT, 1000)
    # Text
    timer_color = (0, 0, 0)
    timer_font = pygame.font.SysFont("Consolas", 120)
    timer_text = timer_font.render(f"{placeholder_time}", True, f"{timer_color}")
    


def main():
    pygame.init()
    # Screen Display
    pygame.display.set_caption("Pomodoro Tomodachi")
    # Resolution
    resolution = (500, 600)
    screen = pygame.display.set_mode(resolution)
    # Background
    background = (28, 0, 61)
    screen.fill(background)
    pygame.display.flip()

    # Game Loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False



if __name__ == "__main__":
    main()
