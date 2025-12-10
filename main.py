import pygame
import sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, PLAYER_RADIUS
from player import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from logger import log_state, log_event

def main():
    print("Starting Asteroids with pygame version:", pygame.version.ver)
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    # initial setup stuffs
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0

    # groups to manage game object instances
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    asteroid_field = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable)

    #main loop
    running = True
    player_one = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2), PLAYER_RADIUS)
    blast_zone = AsteroidField()
    
    while running:
        log_state()
        dt = (game_clock.tick(60) / 1000)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                return
        screen.fill("black")
        
        #print("delta time:", dt)
       
        #old individual update and draw calls for player replaced by group calls
        #player_one.update(dt)
        #player_one.draw(screen)
    
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(player_one) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            pass
        for object in drawable:
            object.draw(screen)

        pygame.display.flip()


if __name__ == "__main__":
    main()
