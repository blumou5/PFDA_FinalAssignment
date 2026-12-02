import pygame

pygame.init()

# button class
class Button():
    def __init__():

# Window Screen

resolution = (500, 600)

screen = pygame.display.set_mode(resolution)
pygame.display.set_caption("Pomodoro Tomodachi")

black = (0, 0, 0)
white = (255, 255, 255)
font = pygame.font.SysFont('zerofour.TTF', 120)

# def pomodoro():


def start_menu():
    while True:
        screen.fill(black)
        mouse = pygame.mouse.get_pos()
        click = pygame.mouse.get_pressed()
