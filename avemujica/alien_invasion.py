import sys
from time import sleep
import pygame
from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from ship import Ship
from Bullet import Bullet
from alien import Alien
class AlienInvasion:
    #管理资源与行为
    def __init__(self):
        #初始化游戏
        pygame.init()#初始化引擎
        self.screen = pygame.display.set_mode((1280, 800))#创建窗口
        pygame.display.set_caption("MortisInvasion")#设置标题
        self.clock = pygame.time.Clock()#帧数
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width,
             self.settings.screen_height))
        pygame.display.set_caption("Mortis Invasion")
        self.stats = GameStats(self)
        self.ship = Ship(self)
        self.sb = Scoreboard(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self._create_fleet()
        self.bg_color = (255, 255, 255)#设置背景颜色
        self.game_active = False#设置游戏结束与开始
        self.play_button = Button(self, "开始游戏")

    def run_game(self):#开始主循环
        while True:
            self._check_events()
            if self.game_active:
                self.ship.update()
                self.bullets.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()
            self.clock.tick(60)#设置帧数

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:  # 按 Q 键退出
                    sys.exit()
                else:
                    self._check_keydown_events(event)  # 处理移动和发射
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos):
        if self.play_button.rect.collidepoint(mouse_pos):
            button_clicked =self.play_button.rect.collidepoint(mouse_pos)#关闭paly键
            self.stats.reset_stats()#重置游戏
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_ships()
            if button_clicked and not self.game_active:
                self.settings.initialize_dynamic_settings()#还原设置
                self.game_active = True
                self.bullets.empty()
                self.aliens.empty()
                self._create_fleet()
                self.ship.center_ship()
                pygame.mouse.set_visible(False)
    def _check_keydown_events(self, event):#响应按下
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
    def _check_keyup_events(self, event):#响应释放
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _fire_bullet(self):#开火
        new_bullet = Bullet(self)
        self.bullets.add(new_bullet)
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _update_bullets(self):#更新子弹位置并删除消失的子弹
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
        #检查是否有子弹击中
        if collisions:
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points *len(aliens)
            self.sb.prep_score()
            self.sb.check_high_score()
        if not self.aliens:
            self.bullets.empty()
            self._create_fleet()
            #如果没有外星人则删除子弹重新生成
            self.settings.increase_speed()
            self.stats.level += 1
            self.sb.prep_level()

    def _update_screen(self):#更新图像
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)
        self.sb.show_score()
        if not self.game_active:
            self.play_button.draw_button()
        pygame.display.flip()

    def _create_fleet(self):#创建多首的怪物舰队
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size#获知当前位置
        current_x, current_y = alien_width, alien_height#指定第一个外星人位置
        while current_y < (self.settings.screen_height - 3 * alien_height):
            #只要下⼀⾏外星⼈y值⼩于屏幕⾼度减去三个外星⼈⾼度的差，就继续添加外星⼈
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width
            #添加一行后重置x
            current_x = alien_width
            current_y += 2 * alien_height

    def _create_alien(self, x_position, y_position):
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)
    def _update_aliens(self):
        self._check_fleet_edges()
        self.aliens.update()#更新外星人位置
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        self._check_aliens_bottom()

    def _check_fleet_edges(self):#到达边缘便改变运动方向
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self.change_fleet_direction()
                break
    def change_fleet_direction(self):#向下移动
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1
    def _ship_hit(self):#响应碰撞
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1#响应碰撞
            self.sb.prep_ships()
            self.bullets.empty()
            self.aliens.empty()#清空子弹和敌人
            self._create_fleet()
            self.ship.center_ship()
            sleep(1)
        else:
            self.game_active = False
            pygame.mouse.set_visible(True)
    def _check_aliens_bottom(self):
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break
if __name__ == '__main__':#运行
    ai = AlienInvasion()
    ai.run_game()
