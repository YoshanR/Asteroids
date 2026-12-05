import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rand_angle = random.uniform(20, 50)
            first_asteroid = self.velocity.rotate(rand_angle)
            second_asteroid = self.velocity.rotate(-rand_angle)
            self.radius -= ASTEROID_MIN_RADIUS
            split_asteroid1 = Asteroid(self.position.x, self.position.y, self.radius)
            split_asteroid2 = Asteroid(self.position.x, self.position.y, self.radius)
            split_asteroid1.velocity = first_asteroid * 1.2
            split_asteroid2.velocity = second_asteroid * 1.2
