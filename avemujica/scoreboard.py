# scoreboard.py
import pygame.font

class Scoreboard:
    """显示得分信息的类"""

    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats
        self.ship_image = ai_game.ship.image

        self.text_color = (30, 30, 30)
        self.font = pygame.font.SysFont(None, 48)

        # 准备所有需要显示的图像
        self.prep_score()
        self.prep_high_score()   # 新增
        self.prep_level()
        self.prep_ships()

    def prep_score(self):
        score_str = f"Score: {self.stats.score:,}"
        self.score_image = self.font.render(score_str, True,
                self.text_color, self.settings.bg_color)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def prep_high_score(self):   # 新增方法
        """将最高分转换为图像"""
        high_score = round(self.stats.high_score, -1)
        high_score_str = f"Highest: {high_score:,}"
        self.high_score_image = self.font.render(high_score_str, True,
                self.text_color, self.settings.bg_color)
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = 20

    def prep_level(self):
        level_str = f"Level: {self.stats.level}"
        self.level_image = self.font.render(level_str, True,
                self.text_color, self.settings.bg_color)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 10

    def prep_ships(self):
        """显示剩余飞船数量（缩略图）"""
        original_width, original_height = self.ship_image.get_size()
        scale_ratio = 30 / original_width
        thumb_width = 30
        thumb_height = int(original_height * scale_ratio)
        self.ship_thumb = pygame.transform.scale(self.ship_image,
                                                 (thumb_width, thumb_height))

        self.ship_positions = []
        for i in range(self.stats.ships_left):
            x = 10 + i * (thumb_width + 5)
            y = 10
            self.ship_positions.append((x, y))

    def check_high_score(self):   # 新增方法，供主类调用
        """检查是否产生新的最高分，如果是则更新显示"""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()

    def show_score(self):
        """在屏幕上绘制所有信息"""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)   # 新增绘制最高分
        self.screen.blit(self.level_image, self.level_rect)
        for x, y in self.ship_positions:
            self.screen.blit(self.ship_thumb, (x, y))