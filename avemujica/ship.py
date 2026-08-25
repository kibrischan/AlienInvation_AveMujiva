import pygame
from pygame.sprite import Sprite
class Ship:#管理飞船的类
    def __init__(self, ai_game):#初始化飞船与初始位置
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()
        self.image = pygame.image.load('images/sakiko.bmp')#获取飞船
        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen_rect.midbottom#将飞船放在中间底部
        self.x = float(self.rect.x)#飞船属性
        self.moving_right = False#移动标志
        self.moving_left = False
        self.ship_speed = 1.5#飞船速度
        self.ship_limit = 3

    def update(self):#根据移动标志移动
        if self.moving_right and self.rect.right <self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
        self.rect.x = self.x
    def blitme(self):#在指定位置绘制飞机
        self.screen.blit(self.image, self.rect)

    def center_ship(self):#放置飞船
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)
