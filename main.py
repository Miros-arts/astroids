import pygame
from constants import *
from player import *
from logger import log_state



def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    clock = pygame.time.Clock()                     # hooks into the pygame clock
    dt = 0.0                                        # 'dt' for delta time.. aka the amount of time passed since last frame drawn
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)         # Create the player sprite at the middle of the screen
    
    while True:
        log_state()                                 # activates the BootDev logger
        for event in pygame.event.get():            # starts the event queue
            if event.type == pygame.QUIT:           # handles what happens if user closes the pygame window
                return                              # aka: close program / stop drawing screen
        
        screen.fill("Black")                        # set screen background to black
        player.draw(screen)
        pygame.display.flip()                       # refresh the screen... aka draw the next frame. 
        dt = clock.tick(60) / 1000                  # .tick returns the amount of time passed since the last time it was called.
        



if __name__ == "__main__":
    main()

