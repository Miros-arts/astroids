import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event

class Asteroid(CircleShape):                                             # The Astroid class! 

    def __init__(self, x: float, y: float, radius: float) -> None:      # sub-class of Circle Shape
        super().__init__(x, y, radius)                                  # unlike player, doesn't rotate, so don't need to add that addition. 
        if self.radius == ASTEROID_MIN_RADIUS:                          # give each astroid a points value
            self.score = 100
        elif self.radius == ASTEROID_MAX_RADIUS:
            self.score = 25
        else:
            self.score = 50
            

    def draw(self, screen) -> None:                                     # overrides the default class draw method
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)     # See: https://www.pygame.org/docs/ref/draw.html#pygame.draw.polygon

    def update(self, dt: float) -> None:                                # overrides the default. 
        self.position += (self.velocity * dt)                           # every tick, change the position based on its velocity. Should move in straight line at constant speed.

    def split(self, player) -> None:                        # What happens when an asteroid is shot
        old_radius = self.radius                            # track how big it currently is
        player.total_score += self.score                    # update the player's score
        self.kill()                                         # remove the sprite
        if self.radius <= ASTEROID_MIN_RADIUS:              # if it was a small one, we're done!
            return
        log_event("asteroid_split")                         # logger hook
        # Generate two new astroids
        spawn_angle = random.uniform(20, 50)                                        # get a random angle for the new asteroids
        spawn_1_vel = pygame.math.Vector2.rotate(self.velocity, spawn_angle)        # create the velocity/angle for the first asteroid
        spawn_2_vel = pygame.math.Vector2.rotate(self.velocity, 0 - spawn_angle)    # same velocity, negative angle for the second
        spawn_radius = old_radius - ASTEROID_MIN_RADIUS                             # set the spawn radius
        spawn_1 = Asteroid(self.position[0], self.position[1], spawn_radius)        # position is the position of the dead asteroid
        spawn_2 = Asteroid(self.position[0], self.position[1], spawn_radius)        
        spawn_1.velocity = spawn_1_vel * 1.2                                        # set the velocities, but make them slightly faster
        spawn_2.velocity = spawn_2_vel * 1.2