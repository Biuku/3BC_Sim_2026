""" May 28, 2025 -- THIRD-BASE COACH SIMULATOR. A project to train 3B-C decision making in high school baseball, using PyGame.

"""

import pygame
import sys
from pygame.locals import *

from baserunner import Baserunner

import os
os.environ['SDL_VIDEO_WINDOW_POS'] = "%d, %d" %(1, 30) # Opens Pygame to top-left of monitor

##### ***** INITIALIZE PYGAME ***** #####
# region

pygame.init()
WIDTH = 3400 #3400 #= optimal for my widescreen
HEIGHT = 1350
screen = pygame.display.set_mode( (WIDTH, HEIGHT) )
fps = 90

# Game clock 
clock = pygame.time.Clock()

## Sizes
BASE_SIZE = 20
LINE_WIDTH = 2
BASE_PATH_LENGTH = 700  # Distance between bases

## Colours
GREEN = (65,152,10) #(34, 139, 34)
WHITE = (255, 255, 255)
BLACK = (2, 2, 2)

"""
green_grass_c = (65,152,10)
extremely_light_gray = (240, 240, 240)
med_gray_c = (128, 128, 128)
dark_gray_c = (47,47,47)
extremely_light_blue_c = (225, 245, 245) 
"""

# region | Draw background    
def draw_background():     
    #screen.blit(diamond, (10, 10))
    pass



# region | Draw field

def draw_field():
    screen.fill(GREEN)

    #center_x, center_y = WIDTH // 2, HEIGHT // 2
    center_x =  WIDTH // 2 - 800  
    center_y = HEIGHT - 450 ## PUSH TOWARD BOTTOM

    # Calculate base positions (home, first, second, third)
    home = (center_x, center_y + BASE_PATH_LENGTH // 2)
    first = (center_x + BASE_PATH_LENGTH // 2, center_y)
    second = (center_x, center_y - BASE_PATH_LENGTH // 2)
    third = (center_x - BASE_PATH_LENGTH // 2, center_y)

    # Draw base paths
    pygame.draw.line(screen, WHITE, home, first, LINE_WIDTH)
    pygame.draw.line(screen, WHITE, first, second, LINE_WIDTH)
    pygame.draw.line(screen, WHITE, second, third, LINE_WIDTH)
    pygame.draw.line(screen, WHITE, third, home, LINE_WIDTH)

    # Draw bases as filled squares
    for base in [home, first, second, third]:
        rect = pygame.Rect(0, 0, BASE_SIZE, BASE_SIZE)
        rect.center = base
        pygame.draw.rect(screen, WHITE, rect)


    """ TEST RECT
    #####################
    ##    Test rect    ##
    #####################
    
    buffer = 20
    x, y = home
    x -=  buffer
    rect = pygame.Rect(0, 0, 20, 30) # left, top, w, h
    rect.center = (x, y)
    pygame.draw.rect(screen, BLACK, rect)
    
    ##########################################
    """


# region
    #####################
    ##    Baserunner   ##
    #####################

center_x =  WIDTH // 2 - 800  
center_y = HEIGHT - 450 ## PUSH TOWARD BOTTOM
RHB_coord = (center_x - 20, center_y + BASE_PATH_LENGTH // 2)

baserunner1 = Baserunner(screen, RHB_coord) 


# endregion

##### ***** MAIN LOOP ***** #####

exit = False

while not exit:
    
    clock.tick(fps)
    
    ## Draw background objects
    screen.fill('white')
    draw_background()

    ### Events ###
    # region  
    for event in pygame.event.get():
    
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        ## Runner movement events
        if event.type == KEYDOWN:

            if event.key == K_ESCAPE:
                exit = True
    # endregion
    
    draw_field()
    
    baserunner1.draw_baserunner()
    
    pygame.display.flip()
    clock.tick(fps) 

# Last line