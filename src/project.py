import pygame, time


# Screen Display
def main():
    pygame.init()
    pygame.time.Clock()
    pygame.display.set_caption("Pomodoro Tomodachi")
    resolution = (400, 500)
    screen = pygame.display.set_mode(resolution)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        pygame.display.flip()

# Clock Input

# Clock / Timer
def countdown_timer(seconds):
    time.sleep(seconds)
    pygame.font.init()

if __name__ == "__main__":
    main()
