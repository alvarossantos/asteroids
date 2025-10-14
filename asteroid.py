from circleshape import CircleShape
import pygame
import random
from constants import ASTEROID_MIN_RADIUS, ASTEROID_POINTS_SMALL, ASTEROID_POINTS_MEDIUM, ASTEROID_POINTS_LARGE 

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    

    def draw(self, screen):
        pygame.draw.circle(
            surface=screen,
            color=(255,255,255),
            center=(int(self.position.x), int(self.position.y)),
            radius=self.radius,
            width=2,
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        points = 0
        
        if self.radius <= ASTEROID_MIN_RADIUS:
            points = ASTEROID_POINTS_SMALL
        elif self.radius <= ASTEROID_MIN_RADIUS * 2:
            points = ASTEROID_POINTS_MEDIUM
        else:
            points = ASTEROID_POINTS_LARGE

        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return points
        
        random_angle = random.uniform(20, 50)

        new_velocity1 = self.velocity.rotate(random_angle)
        new_velocity2 = self.velocity.rotate(-random_angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1.velocity = new_velocity1 * 1.2
        
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2.velocity = new_velocity2 * 1.2

        return points