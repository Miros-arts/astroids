import pygame
import sys
from constants import *
from player import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from logger import log_state, log_event


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # ---
    # game initialization

    pygame.init()
    clock = pygame.time.Clock()                                         # hooks into the pygame clock
    dt: float = 0.0                                                     # 'dt' for delta time.. aka the amount of time passed since last frame drawn
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))     # create the screen
    
    updatable = pygame.sprite.Group()                                   # Create an empty group for updatable sprites - aka, sprites that aren't nessisarily on screen
    drawable = pygame.sprite.Group()                                    # Create an empty group for drawable sprites - ones that ARE on screen
    asteroids = pygame.sprite.Group()                                   # empty group for all astroids
    shots = pygame.sprite.Group()                                       # " all shots

    Player.containers = (updatable, drawable)                           # Adds all future instances of a Player to those groups. Container is defined in CircleShape
    Asteroid.containers = (updatable, drawable, asteroids)              # ditto for astroids
    AsteroidField.containers = (updatable)                              # ditto field
    Shot.containers = (updatable, drawable, shots)                      # ditto shots
    
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)                    # Create the player sprite at the middle of the screen
    field = AsteroidField()
    
    
    font = pygame.font.Font(None, 30)
             
    # ---
    # game loop

    while True:
        log_state()                                 # activates the BootDev logger

        for event in pygame.event.get():            # starts the event queue
            if event.type == pygame.QUIT:           # handles what happens if user closes the pygame window
                return                              # aka: close program / stop drawing screen
        
        screen.fill("Black")                        # set screen background to black. This needs to be in the game loop to "refresh" the black screen and erase old sprites.
        dt = clock.tick(60) / 1000                  # .tick returns the amount of time passed since the last time it was called.
        updatable.update(dt)                        # updates the location of all sprites in the updatable group
        
        player.display_score(screen)                # display the score in the top-left corner

        for rock in asteroids:                      # iterate over all the astroids
            if rock.collides_with(player):          # determine player collison. if there is a collision with the player
                log_event("player_hit")             # log the event
                print(f"Game over! Your score was: {player.total_score}")                 # print to console
                sys.exit()                          # and auto-exit the game

            for shot in shots:                      # while going thru astroids, also iterate over all the shots on screen
                if rock.collides_with(shot):        # if the shot hits an astroid
                    log_event("asteroid_shot")      # log it
                    rock.split(player)              # split the asteroid and update the player's score
                    shot.kill()                     # and kill the shot
        
        for sprite in drawable:                     # loop over the sprites in the drawable group 
            sprite.draw(screen)                     # draw the sprites at the location set on its rotation/movement
        
        pygame.display.flip()                       # refresh the screen... aka draw current frame. This should end the loop.


    # end of game loop
    # ---
        
        



if __name__ == "__main__":
    main()

