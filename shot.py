import circleshape
from constants import *
import pygame

class Shot(circleshape.CircleShape):
    def __init__(self, x, y, rotation):
        super().__init__(x, y, SHOT_RADIUS)
        self.rotation = rotation
        self.velocity = pygame.Vector2(0, -1).rotate(rotation) * 400
    
    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius)
    
    def update(self, dt):
        self.position += self.velocity * dt