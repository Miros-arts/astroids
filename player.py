import pygame
from circleshape import CircleShape
from shot import Shot
from constants import *

class Player(CircleShape):       # our player's class, inheriting from Circle Shape

    def __init__(self, x: float, y: float):             # when we call the class, we only need to provide it's location
        super().__init__(x, y, PLAYER_RADIUS)           # the radius comes from the constant
        self.rotation: float = 0
        self.shoot_timer: float = 0                     # cooldown between shots firing
        self.total_score = 0                            # give player a starting score of 0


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
        self.shoot_timer -= dt      # GB: decrease the shot timer by the delta time / change in time

        if keys[pygame.K_a]:
            self.rotate(0 - dt)     # GB: rotate left using the delta time. `0 - dt` to make dt negative
        if keys[pygame.K_d]:
            self.rotate(dt)         # GB: ditto, but for right
        if keys[pygame.K_s]:
            self.move(0 - dt)       # GB: move backwards
        if keys[pygame.K_w]:
            self.move(dt)           # GB: and forward
        if keys[pygame.K_SPACE]:
            self.shoot()            # GB: shoot the puck!
    # end provided code
    # -----

    def draw(self, screen) -> None:
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)  # See: https://www.pygame.org/docs/ref/draw.html#pygame.draw.polygon

    def rotate(self, dt) -> None:     # dt aka Delta Time
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt) -> None:
        # -----
        # ### provided code
        # This modifies the player's position using the following math:
        # 1) Start with a unit vector pointing straight down from (0, 0) to (0, 1). 
        #    - Pygame's screen coordinates reverse the usual Cartesian y direction. Positive y offsets move down, and negative ones move up.
        # 2) Rotate that vector by the player's rotation, so it's pointing in the same direction as the player.
        # 3) Import the PLAYER_SPEED constant and multiply the vector by PLAYER_SPEED * dt so that the vector is the length the player should move during this frame.
        # 4) Add the vector to the player's position to move them.
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
        ### end provided code
        # -----

    def shoot(self) -> None:
        if self.shoot_timer > 0:                                                    # check the shot cooldown. if it's on cd, return without firing
            return
        else:                                                                       # otherwise, reset the cooldown timer
            self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS

        new_shot = Shot(self.position[0],self.position[1])                          # create a new shot at the player's position

        shot_vector = pygame.Vector2(0, 1)                                          # Set direction and speed, similar to move(): start with a basic vector
        rotated_shot_vector = shot_vector.rotate(self.rotation)                     # match the player's rotation so it fires in the direction you are facing
        rotated_with_speed_shot_vector = rotated_shot_vector * PLAYER_SHOOT_SPEED   # add that rotation to the shot speed
        new_shot.velocity += rotated_with_speed_shot_vector                         # set the velocity based on rotation and speed
        
    def display_score(self, screen) -> None:                                        # renders text on the screen to show the player's score
        font = pygame.font.Font(None, 30)                                           # defines the font. None = default
        score = font.render(f"Score: {self.total_score}", False, "white", None)     # define the text string and formatting
        screen.blit(score, (10, 10))                                                # where is the text rendering (the screen variable), and what coords from top-left
    
        