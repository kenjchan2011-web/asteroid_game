import pygame
from circleshape import CircleShape
import constants


class Shot(CircleShape):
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