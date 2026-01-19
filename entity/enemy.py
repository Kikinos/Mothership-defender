import pygame
import random
from .entity import Entity
import settings
from utils import resource_manager


class Enemy(Entity):
    
    def __init__(self, speed_multiplier=1.0):
        size_multiplier = random.uniform(1.0, settings.ENEMY_SIZE_MAX_MULTIPLIER)
        size = int(settings.ENEMY_SIZE * size_multiplier)
        size = max(size, settings.ENEMY_SIZE)

        x = random.randint(0, max(0, settings.SCREEN_WIDTH - size))
        y = -size
        
        enemy_image = resource_manager.load_image(
            'meteor.png', 
            (size, size), 
            settings.RED
        )
        super().__init__(x, y, size, size, settings.RED, enemy_image)
        self.speed = min(settings.ENEMY_SPEED * speed_multiplier, settings.MAX_SPEED)
        self.points = settings.POINTS_PER_ENEMY
        
    def update(self):
        self.rect.y += self.speed
        
    def is_off_screen(self):
        return self.rect.y > settings.SCREEN_HEIGHT
    
    def hits_player(self, player):
        return self.rect.colliderect(player.rect)
