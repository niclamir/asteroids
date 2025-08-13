import pygame
from circleshape import *
from constants import *
from shot import *

class Player(CircleShape):

    def __init__(self, pos_x, pos_y, shots_group):
        super().__init__(pos_x, pos_y,PLAYER_RADIUS)
        self.rotation = 0
        self.shots_group = shots_group
        self.shoot_timer = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def draw(self, screen):
        pygame.draw.polygon(screen, (255,255,255), self.triangle(),2)

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            if self.shoot_timer < 0:
                self.shoot()
                self.shoot_timer = PLAYER_SHOOT_COOLDOWN
        self.shoot_timer -= dt


    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def shoot(self):
        # Create a new Vector2 pointing forward
        direction = pygame.Vector2(0, 1).rotate(self.rotation)
        velocity = direction * PLAYER_SHOOT_SPEED
        shot = Shot(int(self.position[0]), int(self.position[1]), velocity)
        self.shots_group.add(shot)
