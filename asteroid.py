from circleshape import *
import pygame
import random
from constants import *
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__( x, y, radius)

    
    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        ang = random.uniform(20, 50)
        vec1 = self.velocity.rotate(ang) * 1.2
        vec2 = self.velocity.rotate(-ang)
        new_asteroid_rad = self.radius - ASTEROID_MIN_RADIUS
        split_asteroid_1 = Asteroid(self.position.x, self.position.y, new_asteroid_rad)
        split_asteroid_2 = Asteroid(self.position.x, self.position.y, new_asteroid_rad)
        split_asteroid_1.velocity = vec1
        split_asteroid_2.velocity = vec2
        self.kill()