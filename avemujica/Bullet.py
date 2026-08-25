import pygame
from pygame.sprite import Sprite
class Bullet(Sprite):
    def __init__(self, ai_game):#创建子弹
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color
        self.rect = pygame.Rect(0, 0,self.settings.bullet_width,self.settings.bullet_height)
        self.rect.midtop = ai_game.ship.rect.midtop
        self.y = float(self.rect.y)#浮点数子弹位置

    def update(self):
        self.y -= self.settings.bullet_speed
        self.rect.y = self.y#更新子弹位置

    def draw_bullet(self):#绘制子弹
        pygame.draw.rect(self.screen, self.color,self.rect)