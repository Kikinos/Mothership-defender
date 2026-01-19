import pygame
import sys
import settings
from entity import Player, Enemy, Bullet, Mothership
from utils import UI, resource_manager


class Game:
    
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode(
            (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT),
            pygame.RESIZABLE | pygame.SCALED
        )
        pygame.display.set_caption("Mothership Defender")
        self.clock = pygame.time.Clock()
        self.ui = UI()
        self.background = resource_manager.load_image(
            'background.png',
            (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT),
            None
        )
        
        self.state = "start"
        self.score = 0
        
        self.player = None
        self.mothership = None
        self.enemies = []
        self.bullets = []
        
        self.last_enemy_spawn = 0
        
        self.game_start_time = 0
        self.last_difficulty_increase = 0
        self.current_spawn_rate = settings.ENEMY_SPAWN_RATE
        self.speed_multiplier = 1.0
        self.difficulty_level = 1
        
    def reset_game(self):
        self.score = 0
        self.mothership = Mothership()
        self.player = Player(
            settings.SCREEN_WIDTH // 2 - settings.PLAYER_SIZE // 2,
            settings.SCREEN_HEIGHT - settings.PLAYER_SIZE - settings.MOTHERSHIP_HEIGHT - 20
        )
        self.enemies = []
        self.bullets = []
        self.last_enemy_spawn = pygame.time.get_ticks()
        self.game_start_time = pygame.time.get_ticks()
        self.last_difficulty_increase = pygame.time.get_ticks()
        self.current_spawn_rate = settings.ENEMY_SPAWN_RATE
        self.speed_multiplier = 1.0
        self.difficulty_level = 1
        self.state = "playing"
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
                
            if event.type == pygame.KEYDOWN:
                if self.state == "start":
                    if event.key == pygame.K_RETURN:
                        self.reset_game()
                    elif event.key in (pygame.K_ESCAPE, pygame.K_q):
                        return False
                        
                elif self.state == "playing":
                    if event.key == pygame.K_p:
                        self.state = "paused"
                    elif event.key == pygame.K_ESCAPE:
                        self.state = "paused"
                    elif event.key == pygame.K_SPACE:
                        if self.player.can_shoot():
                            x, y = self.player.get_shoot_position()
                            self.bullets.append(Bullet(x, y))
                            
                elif self.state == "paused":
                    if event.key == pygame.K_ESCAPE:
                        self.state = "start"
                    else:
                        self.state = "playing"
                        
                elif self.state == "game_over":
                    if event.key == pygame.K_r:
                        self.reset_game()
                    elif event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                        self.state = "start"
                        
        return True
    
    def update(self):
        if self.state != "playing":
            return
            
        keys_pressed = pygame.key.get_pressed()
        self.player.update(keys_pressed, lower_bound=self.mothership.rect.top)
        
        current_time = pygame.time.get_ticks()
        
        if current_time - self.last_difficulty_increase > settings.DIFFICULTY_INCREASE_INTERVAL:
            self.last_difficulty_increase = current_time
            self.difficulty_level += 1
            
            self.current_spawn_rate = max(
                settings.SPAWN_RATE_MIN,
                self.current_spawn_rate - settings.SPAWN_RATE_DECREASE
            )
            
            self.speed_multiplier = min(
                settings.MAX_SPEED / settings.ENEMY_SPEED,
                self.speed_multiplier + settings.SPEED_INCREASE
            )
        
        if current_time - self.last_enemy_spawn > self.current_spawn_rate:
            self.enemies.append(Enemy(self.speed_multiplier))
            self.last_enemy_spawn = current_time
            
        for enemy in self.enemies[:]:
            enemy.update()
            
            if enemy.hits_player(self.player):
                self.enemies.remove(enemy)
                if not self.player.take_damage():
                    self.state = "game_over"
                continue
                
            if enemy.rect.bottom >= self.mothership.rect.top:
                if enemy.rect.colliderect(self.mothership.rect):
                    self.enemies.remove(enemy)
                    if not self.mothership.take_damage():
                        self.state = "game_over"
                        
            elif enemy.is_off_screen():
                self.enemies.remove(enemy)
                    
        for bullet in self.bullets[:]:
            bullet.update()
            
            if bullet.is_off_screen():
                self.bullets.remove(bullet)
                continue
                
            for enemy in self.enemies[:]:
                if bullet.hits_enemy(enemy):
                    self.bullets.remove(bullet)
                    self.enemies.remove(enemy)
                    self.score += enemy.points
                    break
                    
    def draw(self):
        if self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill(settings.BLACK)
        
        if self.state == "start":
            self.ui.draw_start_screen(self.screen)
            
        elif self.state == "playing":
            self.mothership.draw(self.screen)
            self.player.draw(self.screen)
            
            for enemy in self.enemies:
                enemy.draw(self.screen)
                
            for bullet in self.bullets:
                bullet.draw(self.screen)
                
            self.ui.draw_score(self.screen, self.score)
            self.ui.draw_lives(self.screen, self.player.lives)
            self.ui.draw_mothership_health(self.screen, self.mothership)
            self.ui.draw_difficulty(self.screen, self.difficulty_level)
            
        elif self.state == "paused":
            self.mothership.draw(self.screen)
            self.player.draw(self.screen)
            for enemy in self.enemies:
                enemy.draw(self.screen)
            for bullet in self.bullets:
                bullet.draw(self.screen)
                
            overlay = pygame.Surface((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
            overlay.set_alpha(128)
            overlay.fill(settings.BLACK)
            self.screen.blit(overlay, (0, 0))
            self.ui.draw_pause(self.screen)
            
        elif self.state == "game_over":
            self.ui.draw_game_over(self.screen, self.score)
            
        pygame.display.flip()
        
    def run(self):
        running = True
        
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(settings.FPS)
            
        pygame.quit()
        sys.exit()
