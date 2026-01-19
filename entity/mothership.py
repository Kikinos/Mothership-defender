import pygame
from .entity import Entity
import settings
from utils import resource_manager


class Mothership(Entity):
    
    def __init__(self):
        width = settings.SCREEN_WIDTH
        height = settings.MOTHERSHIP_HEIGHT
        x = 0
        y = settings.SCREEN_HEIGHT - height
        
        mothership_image = resource_manager.load_image(
            'mothership.png', 
            (width, height), 
            None
        )
        
        super().__init__(x, y, width, height, settings.BLUE, mothership_image)
        self.lives = settings.MOTHERSHIP_LIVES
        self.max_lives = settings.MOTHERSHIP_LIVES
        
        if mothership_image is None:
            self._create_gradient_surface()
        
    def _create_gradient_surface(self):
        for i in range(self.height):
            intensity = int(100 + (155 * i / self.height))
            color = (0, intensity // 2, intensity)
            pygame.draw.line(self.image, color, (0, i), (self.width, i))
            
        pygame.draw.rect(self.image, settings.CYAN, (0, 0, self.width, 5))
        
        for x in range(50, self.width - 50, 100):
            pygame.draw.circle(self.image, settings.GREEN, (x, self.height // 2), 8)
            
    def take_damage(self):
        self.lives -= 1
        return self.lives > 0
    
    def get_health_percentage(self):
        return self.lives / self.max_lives if self.max_lives > 0 else 0
