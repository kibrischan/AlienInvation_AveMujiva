class Settings:#储存设置
    def __init__(self):
        self.screen_width = 1280
        self.screen_height = 800
        self.bg_color = (255, 255, 255)
        # 飞船设置
        self.ship_speed = 1.5#飞船速度
        self.ship_limit = 3  # 玩家拥有的飞船数
        # ⼦弹设置
        self.bullet_speed = 2.0#弹速
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3 #限制最大子弹数
        #外星人设置
        self.alien_speed = 1.0
        self.fleet_drop_speed = 10
        self.fleet_direction = 1#1表示向右动，-1表示向左
        #难度设置
        self.speedup_scale = 1.1#每轮节奏加快10%
        self.score_scale = 1.5#每轮分数增加50%
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        self.ship_speed = 1.5
        self.bullet_speed = 2.5
        self.alien_speed = 1.0
        self.fleet_direction = 1#1代表向右
        self.alien_points = 50#杀一个五十分

    def increase_speed(self):
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)
