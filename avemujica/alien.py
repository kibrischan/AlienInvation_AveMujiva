import pygame
from pygame.sprite import Sprite
class Alien(Sprite):
    def __init__(self, ai_game):#设置睦的初始位置
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.image = pygame.image.load('images/mortis.bmp')#加载图像
        self.rect = self.image.get_rect()
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height #出生在左上角
        self.x = float(self.rect.x)#储存位置

    def check_edges(self):#判断是否移动至边界
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

    def update(self):
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x