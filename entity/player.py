import pygame
from .entity import Entity
import settings
from utils import resource_manager


class Player(Entity):
    
    def __init__(self, x, y):
        player_image = resource_manager.load_image(
            'spaceship.png', 
            (settings.PLAYER_SIZE, settings.PLAYER_SIZE), 
            settings.CYAN
        )
        super().__init__(x, y, settings.PLAYER_SIZE, settings.PLAYER_SIZE, settings.CYAN, player_image)
        self.speed = settings.PLAYER_SPEED
        self.last_shot_time = 0
        self.lives = settings.INITIAL_LIVES
        
    def update(self, keys_pressed, lower_bound=None):
        if keys_pressed[pygame.K_LEFT] or keys_pressed[pygame.K_a]:
            self.rect.x -= self.speed
            if self.rect.x < 0:
                self.rect.x = 0
                
        if keys_pressed[pygame.K_RIGHT] or keys_pressed[pygame.K_d]:
            self.rect.x += self.speed
            if self.rect.x > settings.SCREEN_WIDTH - self.width:
                self.rect.x = settings.SCREEN_WIDTH - self.width
                
        if keys_pressed[pygame.K_UP] or keys_pressed[pygame.K_w]:
            self.rect.y -= self.speed
            if self.rect.y < 0:
                self.rect.y = 0
                
        if keys_pressed[pygame.K_DOWN] or keys_pressed[pygame.K_s]:
            self.rect.y += self.speed
            max_y = settings.SCREEN_HEIGHT - self.height
            if lower_bound is not None:
                max_y = min(max_y, lower_bound - self.height)
            if self.rect.y > max_y:
                self.rect.y = max_y
    
    def can_shoot(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_shot_time > settings.PLAYER_FIRE_RATE:
            self.last_shot_time = current_time
            return True
        return False
    
    def get_shoot_position(self):
        return (self.rect.centerx, self.rect.top)
    
    def take_damage(self):
        self.lives -= 1
        return self.lives > 0
