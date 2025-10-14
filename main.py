import sys
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    pygame.display.set_caption("Asteroids")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable,)
    
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    dt = 0

    score = 0
    font = pygame.font.Font(None, 36)

    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        updatable.update(dt)
        
        if not player.invulnerable:
            for asteroid in asteroids:
                if asteroid.collides_with(player):
                    player.lives -= 1
                    print(f"Vidas restantes: {player.lives}")
                    
                    if player.lives > 0:
                        player.respawn()
                    else:
                        print("Game Over!")
                        sys.exit()

        for shot in shots.copy():
            for asteroid in asteroids.copy():
                if shot.collides_with(asteroid):
                    print("Acertou asteroide!")
                    shot.kill()
                    points = asteroid.split()
                    score += points
                    print(f"Pontos: {points} | Total: {score}")
                    break

        screen.fill("black") 
        
        for obj in drawable:
            obj.draw(screen)
        
        pygame.display.flip()
        
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))

        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
