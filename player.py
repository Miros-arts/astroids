import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED

class Player(CircleShape):       # our player's class, inheriting from Circle Shape

    def __init__(self, x: float, y: float):             # when we call the class, we only need to provide it's location
        super().__init__(x, y, PLAYER_RADIUS)       # the radius comes from the constant
        self.rotation: float = 0


    # -----
    # code provided by boot dev
    # "The math of drawing a triangle can be a bit tricky, so we've written the method for you"

    # in the Player class
    def triangle(self) -> list[pygame.Vector2]:                 # GB: player looks like a triangle, tho collision is a circle
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(0 - dt)     # GB: rotate left using the delta time. `0 - dt` to make dt negative
        if keys[pygame.K_d]:
            self.rotate(dt)         # GB: ditto, but for right
    # end provided code
    # -----

    def draw(self, screen) -> None:
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)  # See: https://www.pygame.org/docs/ref/draw.html#pygame.draw.polygon

    def rotate(self, dt) -> None:     # dt aka Delta Time
        self.rotation += PLAYER_TURN_SPEED * dt


