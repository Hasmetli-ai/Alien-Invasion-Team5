class Settings():
    
    def __init__(self):
        self.screen_width=(1200)
        self.screen_height=(720)
        self.bg_color=(230,230,230)
        
        self.speedup_scale=1.1
        #uzayli gemileri ucun
        self.ship_limit=3
        
        #Gulleler ucun
        
        self.bullet_width=3
        self.bullet_height=15
        self.bullet_color=160,32,240
        self.bullets_allowed=3
        
    
        #Uzaylularin settingsi
        
        self.fleet_drop_speed=10
        self.alien_points=50
        #alienlerin suretlenme skalasi
        self.scores_scales=1.5
        #oyunun suretlenmesi
        self.game_speed_scale=1.1
    def initailazing_dynamic_settings(self):
        """Zaman amiline gore deyisir bunalarda"""
        self.ship_speed_factor=1.5
        self.bullet_speed_factor=3
        self.alien_speed_factor=0.3
        self.fleet_direction=1
    def speedup(self):
        self.ship_speed*=self.speedup_scale
        self.bullet_speed_factor*=self.speedup_scale
        self.alien_speed_factor*=self.speedup_scale
        self.alien_points+=int(self.alien_points*self.scores_scales)
        #BURASI AYDINDI MENCE