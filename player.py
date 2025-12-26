from circleshape import CircleShape
import constants
import pygame
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y, PLAYER_RADIUS):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.timer = 0
    
    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        # 1. Get the 3 points of the triangle based on current position/rotation
        points = self.triangle()
        
        # 2. Draw the polygon on the screen
        # Arguments: surface, color, list of points, width
        pygame.draw.polygon(screen, "white", points, constants.LINE_WIDTH)
    
    def triangle(self):
        # This helper method calculates the three vertices of the ship
        # based on self.position, self.radius, and self.rotation
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def rotate(self, dt):
        self.rotation += constants.PLAYER_TURN_SPEED * dt

    def update(self, dt):

        if self.timer > 0:
            self.timer -= dt
            
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        elif keys[pygame.K_d]:
            self.rotate(dt)
        elif keys[pygame.K_w]:
            self.move(dt)
        elif keys[pygame.K_x]:
            self.move(-dt)
        elif keys[pygame.K_SPACE]:
            if self.timer <= 0:
                self.shoot()


    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * constants.PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        self.timer = constants.PLAYER_SHOOT_COOLDOWN_SECONDS

        # 1. Create a new Shot instance at the player's position
        new_shot = Shot(self.position.x, self.position.y, constants.SHOT_RADIUS)
        velocity_vector = pygame.Vector2(0, 1)
        velocity_vector = velocity_vector.rotate(self.rotation)
    
        # 4. Scale the vector by the speed constant
        new_shot.velocity = velocity_vector * constants.PLAYER_SHOOT_SPEED
