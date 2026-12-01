import pygame

def countdown_timer():
    # Clock
    clock = pygame.time.Clock()


def main():
    pygame.init()
    # Screen Display
    pygame.display.set_caption("Pomodoro Tomodachi")
    # Resolution
    resolution = (500, 600)
    screen = pygame.display.set_mode(resolution)
    # Game Loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        pygame.display.flip()


if __name__ == "__main__":
    main()
