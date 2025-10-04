from images import *
#from parametrs import *
from player import *
#from attack import *

class Enemy(Player):
    def __init__(self, image, x, y, speed, health):
        self.type = 0
        self.image = image
        self.image_prioritet = 0
        self.image_damage = 0
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.sx = x
        self.sy = y
        self.dx = 0
        self.dy = 0
        self.vel_x = 0
        self.vel_y = 0
        self.fall = False
        self.jump = False
        self.dzrect = 0
        self.azrect = 0
        self.dzshow = False
        self.speed = speed
        self.damage = 0
        self.fullhealth = health
        self.health = self.fullhealth
        self.start_attack = 0
        self.weapon = None
        self.weapon_cd = 0
        self.frame = 0
        self.dzframe = 0
        self.anim = False
        self.orientation = 0
        self.vzy = 0 #vision zone y
        self.vzx = 0
        self.viewplayer = False
        self.move = False
    def update(self):
        self.image_prioritet = 0
        self.dzshow = False
        if self.azrect.colliderect(player.rect) and self.weapon_cd < 0:
            self.weapon_cd = self.weapon.cooldown
            self.start_attack = True
            self.dzframe = 0
        if self.start_attack:
            self.attack()
        else:
            self.weapon_cd -= 1
        self.dx += self.vel_x
        self.dy += self.vel_y
        self.dy -= (current.level.bg.old_rect.y - current.level.bg.rect.y)
        self.dx -= (current.level.bg.old_rect.x - current.level.bg.rect.x)
        self.old_rect = self.rect.copy()
        if self.vel_x < 0:
            self.vel_x += 1
            if self.vel_x > 0:
                self.vel_x = 0
        elif self.vel_x > 0:
            self.vel_x -= 1
            if self.vel_x < 0:
                self.vel_x = 0
        #self.rect.width = self.image.get_rect().width
        #self.rect.height = self.image.get_rect().height
        self.rect.x += self.dx
        self.collision("horizontal", current.level.platforms)
        self.dx = 0
        self.vel_y += forjcount
        if self.vel_y > 0:
            self.fall = True
        self.rect.y += self.dy
        self.collision("vertical", current.level.platforms)    
        self.dy = 0
        self.azrect.move_ip(self.rect.x - self.old_rect.x, self.rect.y - self.old_rect.y)
        if self.health != self.fullhealth:
            self.healthbar()
        self.sy -= self.old_rect.y - self.rect.y
        self.sx -= self.old_rect.x - self.rect.x
    def collision(self, axis, platforms):
        for platform in platforms:
            if platform.rect.colliderect(self.rect):
                if axis == "horizontal":
                    #left
                    if self.rect.left <= platform.rect.right and self.old_rect.left >= platform.old_rect.right:
                        self.rect.left += (platform.rect.right - self.rect.left)
                    #right
                    if self.rect.right >= platform.rect.left and self.old_rect.right <= platform.old_rect.left:
                        self.rect.right += (platform.rect.left - self.rect.right)
                else:#vertical
                    #top
                    if self.rect.top <= platform.rect.bottom and self.old_rect.top >= platform.old_rect.bottom:
                        self.rect.top += (platform.rect.bottom - self.rect.top)
                        self.vel_y = 0
                        self.dy = 0
                    #bottom
                    if self.rect.bottom >= platform.rect.top and self.old_rect.bottom <= platform.old_rect.top:
                        self.rect.bottom += (platform.rect.top - self.rect.bottom)
                        if 1:#not self.jump:
                            self.vel_y = 0
                            self.dy = 0
                        self.fall = False
                    #else: self.fall = True
    def vision(self):
        self.viewplayer = True
        if not ((self.rect.right + self.vzx >= player.rect.centerx and self.rect.right <= player.rect.centerx) or (self.rect.left - self.vzx <= player.rect.centerx and self.rect.left >= player.rect.centerx)):
            self.viewplayer = False
        elif not ((self.rect.top - self.vzy <= player.rect.bottom) or (self.rect.bottom + self.vzx >= player.rect.top)):
            self.viewplayer = False
        else:
            for platform in current.level.platforms:
                if ((platform.rect.centerx >= self.rect.right and platform.rect.centerx <= player.rect.left) or (platform.rect.centerx <= self.rect.left and platform.rect.centerx >= player.rect.right)) and (platform.rect.top <= (self.rect.top + player.rect.top)/2 and platform.rect.bottom >= (self.rect.bottom + player.rect.bottom)/2):#((platform.rect.top > self.rect.bottom and platform.rect.bottom < player.rect.top) or (platform.rect.bottom < self.rect.top and platform.rect.top > player.rect.bottom)):
                    self.viewplayer = False 
                elif ((platform.rect.top >= self.rect.bottom and platform.rect.bottom <= player.rect.top) or (platform.rect.bottom <= self.rect.top and platform.rect.top >= player.rect.bottom)) and (platform.rect.left <= (self.rect.left + player.rect.left)/2 and platform.rect.right >= (self.rect.right + player.rect.right)/2):
                    self.viewplayer = False
        return self.viewplayer
    def moving(self):
        self.move = False
        self.anim = False
        if self.vision():
            if player.rect.centerx < self.rect.left:
                self.orientation = 1
                self.dx -= self.speed      
                if self.image_prioritet <= 1 and not (self.fall or self.jump or self.vel_y > forjcount):
                    self.image_prioritet = 1
                    animation(self, EelRun[self.orientation], 1)
                    self.anim = True
                self.move = True
            elif player.rect.centerx > self.rect.right:
                self.orientation = 0
                self.dx += self.speed      
                if self.image_prioritet <= 1 and not (self.fall or self.jump or self.vel_y > forjcount):
                    self.image_prioritet = 1
                    animation(self, EelRun[self.orientation], 1)
                    self.anim = True
                self.move = True
        if not self.move:
            if self.image_prioritet == 0:
                self.image = EelNotMove[self.orientation]
            self.frame = 0
        if self.health <=0:
            self.death()
    def attack(self):
        """if self.type == "Eel":
            self.dzshow = True
            if animation(self, DZEel[self.orientation], speed = 0.4, repet = 1, clas = 'dz') == "finish":
                self.start_attack = False
            if self.orientation == 0:
                if self.dzimage == DZEel[self.orientation][0]:
                    self.damage = self.damage
                    self.dzrect.x = self.rect.x - 1*3
                    self.dzrect.y = self.rect.y
                elif self.dzimage == DZEel[self.orientation][1]:
                    self.damage = self.damage/2
                    self.dzrect.x = self.rect.x - 3*3
                    self.dzrect.y = self.rect.y
                elif self.dzimage == DZEel[self.orientation][2]:
                    self.damage = 1
                    self.dzrect.x = self.rect.x - 5*3
                    self.dzrect.y = self.rect.y
            if self.orientation == 1:
                if self.dzimage == DZEel[self.orientation][0]:
                    self.damage = self.damage
                    self.dzrect.x = self.rect.x + 2*3
                    self.dzrect.y = self.rect.y
                elif self.dzimage == DZEel[self.orientation][1]:
                    self.damage = self.damage/2
                    self.dzrect.x = self.rect.x + 1*3
                    self.dzrect.y = self.rect.y
                elif self.dzimage == DZEel[self.orientation][2]:
                    self.damage = 1
                    self.dzrect.x = self.rect.x 
                    self.dzrect.y = self.rect.y
        attack(self)"""
        if self.weapon_cd <= 0:
            self.dzframe = 0
            self.weapon_cd = self.weapon.cooldown
            #self.anim = True        
        if animation(self, self.weapon.dzimages[self.orientation], speed = self.weapon.dzspeed, repet = 1, clas = "dz", dzpose=self.orientation) == "finish":
            self.start_attack = False
        self.dzshow = True
        attack(self)
        self.move = True 
    def healthbar(self):
        pygame.draw.line(virtual_surface, (156,48,44), (self.rect.centerx - (self.rect.width/2)/self.fullhealth*self.health, self.rect.top-3*3), (self.rect.centerx + (self.rect.width/2)/self.fullhealth*self.health, self.rect.top-3*3), 4)
    def death(self):
        enemys.remove(self)

def enemy_spawn(type, x, y, speed, health, vel_x=0, vel_y=0):
    if type == "Eel":
        global eelscount
        eels.append(Enemy(EelNotMove[0], x, y, speed/FPS*48, health))
        eels[eelscount].vzy = 400
        eels[eelscount].vzx = 400
        eels[eelscount].azrect = pygame.rect.Rect(x-5*3, y-2*3, eels[eelscount].rect.width+7*3, eels[eelscount].rect.height+2*3+2*3)
        eels[eelscount].type = type
        eels[eelscount].weapon = eels_attack
        eels[eelscount].image_damage = EelDamage
        enemys.append(eels[eelscount])
        defenders_list.append(eels[eelscount])
        eelscount += 1
    enemys[len(enemys)-1].vel_x = vel_x
    enemys[len(enemys)-1].vel_y = vel_y

enemys = []

eels = []
eelscount = 0