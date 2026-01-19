import pygame


class Entity(pygame.sprite.Sprite):
    
    def __init__(self, x, y, width, height, color, image=None):
        super().__init__()
        
        if image:
            self.image = image
        else:
            self.image = pygame.Surface((width, height))
            self.image.fill(color)
            
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.width = width
        self.height = height
        self.color = color
        
    def update(self):
        pass
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
