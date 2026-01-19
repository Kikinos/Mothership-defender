import pygame
import settings


class UI:
    
    def __init__(self):
        pygame.font.init()
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 36)
        
    def draw_score(self, screen, score):
        score_text = self.font_small.render(f"Skóre: {score}", True, settings.WHITE)
        screen.blit(score_text, (10, 10))
        
    def draw_lives(self, screen, lives):
        lives_text = self.font_small.render(f"Životy: {lives}", True, settings.WHITE)
        screen.blit(lives_text, (10, 50))
    
    def draw_mothership_health(self, screen, mothership):
        health_text = self.font_small.render(f"Mothership: {mothership.lives}/{mothership.max_lives}", True, settings.WHITE)
        screen.blit(health_text, (settings.SCREEN_WIDTH - 250, 10))
        
        bar_width = 150
        bar_height = 20
        bar_x = settings.SCREEN_WIDTH - 250
        bar_y = 45
        
        pygame.draw.rect(screen, settings.RED, (bar_x, bar_y, bar_width, bar_height))
        
        current_width = int(bar_width * mothership.get_health_percentage())
        if current_width > 0:
            health_percent = mothership.get_health_percentage()
            if health_percent > 0.6:
                color = settings.GREEN
            elif health_percent > 0.3:
                color = settings.YELLOW
            else:
                color = (255, 100, 0)
            pygame.draw.rect(screen, color, (bar_x, bar_y, current_width, bar_height))
        
        pygame.draw.rect(screen, settings.WHITE, (bar_x, bar_y, bar_width, bar_height), 2)
    
    def draw_difficulty(self, screen, level):
        difficulty_text = self.font_small.render(f"Úroveň: {level}", True, settings.YELLOW)
        screen.blit(difficulty_text, (10, 90))
        
    def draw_game_over(self, screen, final_score):
        game_over_text = self.font_large.render("GAME OVER", True, settings.RED)
        score_text = self.font_medium.render(f"Finální skóre: {final_score}", True, settings.WHITE)
        restart_text = self.font_small.render("R: Restart | Q/Esc: Menu", True, settings.WHITE)
        
        game_over_rect = game_over_text.get_rect(center=(settings.SCREEN_WIDTH // 2, settings.SCREEN_HEIGHT // 2 - 50))
        score_rect = score_text.get_rect(center=(settings.SCREEN_WIDTH // 2, settings.SCREEN_HEIGHT // 2 + 20))
        restart_rect = restart_text.get_rect(center=(settings.SCREEN_WIDTH // 2, settings.SCREEN_HEIGHT // 2 + 80))
        
        screen.blit(game_over_text, game_over_rect)
        screen.blit(score_text, score_rect)
        screen.blit(restart_text, restart_rect)
        
    def draw_pause(self, screen):
        pause_text = self.font_large.render("GAME PAUSED", True, settings.YELLOW)
        info_text = [
            "Esc: Hlavní menu",
            "Jiná klávesa: Pokračovat"
        ]
        pause_rect = pause_text.get_rect(center=(settings.SCREEN_WIDTH // 2, settings.SCREEN_HEIGHT // 2 - 40))
        screen.blit(pause_text, pause_rect)
        
        y = settings.SCREEN_HEIGHT // 2 + 10
        for line in info_text:
            text = self.font_small.render(line, True, settings.WHITE)
            rect = text.get_rect(center=(settings.SCREEN_WIDTH // 2, y))
            screen.blit(text, rect)
            y += 40
        
    def draw_start_screen(self, screen):
        title_text = self.font_large.render("MOTHERSHIP DEFENDER", True, settings.CYAN)
        instructions_text = [
            "Chraňte mateřskou loď před meteory!",
            "",
            "Ovládání: Šipky nebo WASD",
            "Střelba: Mezerník",
            "Pauza: Esc (nebo P)",
            "",
            "ENTER: Start hry",
            "Q nebo Esc: Ukončit"
        ]
        
        title_rect = title_text.get_rect(center=(settings.SCREEN_WIDTH // 2, 150))
        screen.blit(title_text, title_rect)
        
        y_offset = 280
        for line in instructions_text:
            text = self.font_small.render(line, True, settings.WHITE)
            text_rect = text.get_rect(center=(settings.SCREEN_WIDTH // 2, y_offset))
            screen.blit(text, text_rect)
            y_offset += 40
