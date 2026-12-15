""" May 28, 2025 -- creating Baserunner class """

import pygame
from pygame.locals import *
import math 


class Baserunner():

    def __init__(self, screen, start_coord):
        
        self.screen = screen
        #self.id = id
        self.x, self.y = start_coord
        self.baserunner_w = 15
        self.basebaserunner_h = 30
        
        self.goal_coord = (0, 0)
        self.base_collided_with = None
        
        #### RuEg stuff #### 
        self.name = None        
        self.occupied_base = None 
        self.attained_base = 0
        self.forced_to_base = 1         
        #self.tagup_base = None  #Let's allow tagups to be forces for now... simplifies
        
        ## Colours
        self.dark_gray_c = (47,47,47)
        self.very_light_blue_c = (225, 245, 245)
        self.colour = self.dark_gray_c 
        
        ## Toggles
        self.moving = False


    def draw_baserunner(self):
        rect = pygame.Rect(0, 0, self.baserunner_w, self.basebaserunner_h)
        rect.center = (self.x, self.y)
        pygame.draw.rect(self.screen, self.dark_gray_c, rect)
        
        if self.moving:
            self.move_baserunner()

    ## Moving = blinking
    def move_baserunner(self): 
        self.colour == self.very_light_blue_c if self.colour == self.dark_gray_c else self.dark_gray_c
        