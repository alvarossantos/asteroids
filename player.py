import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_COOLDOWN, PLAYER_LIVES, PLAYER_INVULNERABILITY_TIME, SCREEN_HEIGHT, SCREEN_WIDTH
from shot import Shot


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0   
        self.add(*Player.containers)
        self.shoot_cooldown_timer = 0

        self.lives = PLAYER_LIVES
        self.invulnerable = False
        self.invulnerability_timer = 0

    def respawn(self):
        self.position = pygame.Vector2(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        self.velocity = pygame.Vector2(0, 0)
        self.invulnerable = True
        self.invulnerability_timer = PLAYER_INVULNERABILITY_TIME

    # python
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        if not self.invulnerable or (self.invulnerable and pygame.time.get_ticks() % 200 < 100):
            pygame.draw.polygon(screen,"white", self.triangle(), 2)
    
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt
    
    def shoot(self):

        if self.shoot_cooldown_timer > 0:
            return
        
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        shot_position = self.position + forward * self.radius

        Shot(shot_position.x, shot_position.y, self.rotation)
        
        self.shoot_cooldown_timer = PLAYER_SHOOT_COOLDOWN
    
    def update(self, dt):

        if self.invulnerable:
            self.invulnerability_timer -= dt
            if self.invulnerability_timer <= 0:
                self.invulnerable = False
        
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
            self.shoot()
        
        if self.shoot_cooldown_timer > 0:
            self.shoot_cooldown_timer -= dt
            if self.shoot_cooldown_timer < 0:
                self.shoot_cooldown_timer = 0
