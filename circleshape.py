import pygame

# -----
# code provided by boot dev

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):                        # Custom class that inherits from pygame's Sprite class
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)        # 3 additional attributes we'll need for the game
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pass

    def update(self, dt: float) -> None:
        # must override
        pass

# end of code provided by boot dev
# -----

    def collides_with(self, other) -> bool:
        # see: https://www.pygame.org/docs/ref/math.html#pygame.math.Vector2.distance_to
        # and https://github.com/search?q=pygame.math.Vector2.distance_to+language%3APython&type=Code&l=Python 
        distance = pygame.math.Vector2.distance_to(self.position,other.position)                    # determine the distance between two objects
        radius = self.radius + other.radius                                                         # determine the combined radius of each obj
        return distance <= radius                                                                   # if true, they've collided