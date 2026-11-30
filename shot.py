import pygame
from circleshape import CircleShape
from constants import *

class Shot(CircleShape):

    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen) -> None:                                     # overrides the default class draw method
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)     # See: https://www.pygame.org/docs/ref/draw.html#pygame.draw.polygon
    
    def update(self, dt: float) -> None:                                # overrides the default. 
        self.position += (self.velocity * dt)                           # every tick, change the position based on its velocity. Should move in straight line at constant speed.