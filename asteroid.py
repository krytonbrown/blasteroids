from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random

class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        split_angle = random.uniform(20, 50)
        split_1 = self.velocity.rotate(split_angle)
        split_2 = self.velocity.rotate(-split_angle)
        split_size = (self.radius - ASTEROID_MIN_RADIUS)
        debris_1 = Asteroid(self.position.x, self.position.y, split_size)
        debris_1.velocity = (split_1 * 1.2)
        debris_2 = Asteroid(self.position.x, self.position.y, split_size)
        debris_2.velocity = (split_2 * 1.2)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += (self.velocity * dt)