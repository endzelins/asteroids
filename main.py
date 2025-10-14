#-- imports --
import pygame
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

#-- game setup --
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))


def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    dt = 0
    clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player_obj = Player(x, y, PLAYER_RADIUS, Shot)
    asteroidable = pygame.sprite.Group()
    Asteroid.containers = (asteroidable, updatable, drawable)
    AsteroidField.containers = (updatable)
    asteroidfield_obj = AsteroidField()
    shootable = pygame.sprite.Group()
    Shot.containers = (shootable, updatable, drawable)


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.Surface.fill(screen, (0, 0, 0))
        updatable.update(dt)
        for asteroid in asteroidable:
            if player_obj.check_collision(asteroid) == True:
                print("Game Over!")
                sys.exit()
        for asteroid in asteroidable:
            for bullet in shootable:
                if asteroid.check_collision(bullet) == True:
                    if asteroid.radius <= ASTEROID_MIN_RADIUS:
                        bullet.kill()
                        asteroid.kill()
                    else:
                        asteroid.split()
                        bullet.kill()
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
