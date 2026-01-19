import pygame
from .entity import Entity
import settings
from utils import resource_manager


class Bullet(Entity):
    
    def __init__(self, x, y):
        bullet_image = resource_manager.load_image(
            'bullet.png', 
            (settings.BULLET_SIZE, settings.BULLET_SIZE * 2), 
            settings.YELLOW
        )
        super().__init__(
            x - settings.BULLET_SIZE // 2,
            y,
            settings.BULLET_SIZE,
            settings.BULLET_SIZE * 2,
            settings.YELLOW,
            bullet_image
        )
        self.speed = settings.BULLET_SPEED
        
    def update(self):
        self.rect.y -= self.speed
        
    def is_off_screen(self):
        return self.rect.y < -self.height
    
    def hits_enemy(self, enemy):
        return self.rect.colliderect(enemy.rect)
