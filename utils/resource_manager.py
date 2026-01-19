import pygame
import os


class ResourceManager:
    
    def __init__(self):
        self.assets_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets')
        self.sprites_path = os.path.join(self.assets_path, 'sprites')
        self.image_cache = {}
        
    def load_image(self, filename, size=None, fallback_color=None):
        cache_key = f"{filename}_{size}"
        if cache_key in self.image_cache:
            return self.image_cache[cache_key].copy()
        
        image_path = os.path.join(self.sprites_path, filename)
        
        try:
            if os.path.exists(image_path):
                image = pygame.image.load(image_path).convert_alpha()
                
                if size:
                    image = pygame.transform.scale(image, size)
                
                self.image_cache[cache_key] = image
                return image.copy()
            else:
                if fallback_color and size:
                    surface = pygame.Surface(size)
                    surface.fill(fallback_color)
                    return surface
                else:
                    return None
                    
        except pygame.error as e:
            print(f"Warning: Could not load image '{filename}': {e}")
            if fallback_color and size:
                surface = pygame.Surface(size)
                surface.fill(fallback_color)
                return surface
            return None
    
    def get_sprites_path(self):
        return self.sprites_path


resource_manager = ResourceManager()
