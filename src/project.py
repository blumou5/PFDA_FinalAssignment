import pygame

# Clock / Timer
def timer():
    # Resolution
    length = 600
    width = 500

    # Clock
    clock = pygame.time.Clock()
    

    # Time Variables
    work_length = 15 # 1500 seconds <-- work = 2 hrs
    break_lenth = 10 # 900 seconds  <--  break = 15 mins

    current_seconds = work_length

    # Timer Text
    timer_font = pygame.font.Font('Consolas', 120)
    timer_text = timer_font.render(f"{work_length}", True, "white")
    timer_text_rect = timer_text.get_rect(center=(width/2, length/2-25))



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
    # Blits
    resolution.blit()


if __name__ == "__main__":
    main()
