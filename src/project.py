import pygame, sys

pygame.init()

def start_menu(): # the beginning of the game
    # create game window
    resolution = (500, 600)
    screen = pygame.display.set_mode(resolution)
    # display title of the game at the top
    # display sprite at the bottom
    # create button class object
    # the hours button will increase or decrease (two buttons) the hours number between 1 and 4
    # the minutes button will increase or decrease (two buttons)the minutes number between 05, 10, 15, and 20
    # start button to move the game into it's countdown state
    # the HOURS and MINUTES values must be saved and used in the countdown state
