import pygame
from circleshape import CircleShape
import constants
import random

from logger import log_event

class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw( self, screen):
        #pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)
        pygame.draw.circle(
            screen,                     # The surface to draw on
            "white",                    # The color
            self.position,              # The center point (Vector2)
            self.radius,                # The radius of the circle
            constants.LINE_WIDTH        # The thickness of the line
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return

        else:
            # Call log_event("asteroid_split") (be sure to import log_event at the top of the file).
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            new_velocity1 = self.velocity.rotate(random_angle)
            new_velocity2 = self.velocity.rotate(-random_angle)
            new_radius = self.radius - constants.ASTEROID_MIN_RADIUS

            new_asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid1.velocity = new_velocity1 * 1.2

            new_asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid2.velocity = new_velocity2 * 1.2

            return new_asteroid1, new_asteroid2
