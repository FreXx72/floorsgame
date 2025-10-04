import pygame
#from images import *
#from parametrs import *
from attack import *

class Player():
    def __init__(self, image, x, y):
        self.image = image
        self.anim = False
        self.interface_image = Interface
        self.image_prioritet = 0
        self.dzimage = DZRepulsor[0][0]
        self.image_damage = playerDamage
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.sx = x
        self.sy = y
        self.dx = 0
        self.temp_dx = self.dx
        self.vel_x = 0
        self.dy = 0
        self.temp_dy = self.dy
        self.vel_y = 0
        self.width = self.rect.width
        self.height = self.rect.height
        self.speed = 0
        #self.speed_multiplier = 0
        self.fall = False
        self.jump = False
        self.move = False
        self.notMove = not self.move
        self.fullhealth = 0
        self.health = 1
        self.damage = 0
        self.attacking = False
        self.start_attack = False
        self.attackfin = True
        self.weapon = whip#hand
        self.weapon_slots = [self.weapon, self.weapon]
        self.inventory = []
        self.weapon_cd = 0
        self.dzrect = 0
        self.dzshow = False
        self.frame = 0
        self.dzframe = 0
        self.interaction = False
        self.interface_temp = 77*3-1
        self.motion = False
        self.orientation = 0
    def show(self):
        #self.rect.width = self.image.get_rect().width
        #self.rect.height = self.image.get_rect().height
        virtual_surface.blit(self.image, (self.sx, self.sy))
    def damage_zone_show(self):
        virtual_surface.blit(self.dzimage, self.dzrect)
    def update(self):
        
        #if self.vel_y < 1 and self.vel_y > 0:
         #   self.vel_y = 1

        self.dx = self.temp_dx #* self.speed_multiplier
        #self.dx += self.vel_x
        if self.vel_x < 0:
            self.vel_x += 1
            if self.vel_x > 0:
                self.vel_x = 0
        elif self.vel_x > 0:
            self.vel_x -= 1
            if self.vel_x < 0:
                self.vel_x = 0

        self.old_rect = self.rect.copy()
        
        #self.rect.width = self.image.get_rect().width
        #self.rect.height = self.image.get_rect().height
        if self.rect.right + self.dx < width_screen and self.rect.left + self.dx > 0:
            self.rect.x += self.dx
            X_limit = False
        else: X_limit = True
        if X_limit:
            if self.rect.right + self.dx > width_screen:
                self.rect.right = width_screen
            elif self.rect.left + self.dx < 0:
                self.rect.left = 0 
            self.vel_x = 0     
        self.dx = 0
        self.collision("horizontal", current.level.platforms)
        self.dy = self.temp_dy
        #self.dy += self.vel_y 
        if self.rect.bottom + self.dy < height_screen and self.rect.top + self.dy > 0:
            self.rect.y += self.dy
            Y_limit = False
            if self.vel_y > forjcount:
                self.fall = True
        else: Y_limit = True
        if Y_limit:
            if self.rect.bottom + self.dy > height_screen:
                self.rect.bottom = height_screen
                self.fall = False
            elif self.rect.top + self.dy < 0:
                self.rect.top = 0 
                self.fall = True
            self.vel_y = 0
        self.collision("vertical", current.level.platforms)    
        self.dy = 0
        #if self.vel_y > 0:
         #   self.fall = True
        if self.anim:
            self.sy -= self.old_rect.y - self.rect.y
            self.sx -= self.old_rect.x - self.rect.x
        else:
            self.sx = self.rect.x
            self.sy = self.rect.y
        #self.show()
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
                    #bottom
                    if self.rect.bottom >= platform.rect.top and self.old_rect.bottom <= platform.old_rect.top:
                        self.rect.bottom += (platform.rect.top - self.rect.bottom)
                        #self.rect.bottom = platform.pcrect.top
                        #current.level.bg.rect.y = platform.bgcrect.top
                        #current.level.bg.rect.y = -(self.rect.bottom - height_screen + current.level.floor.rect.height)* (height_screen / (height_screen-self.height - (current.level.floor.rect.height) - (current.level.ceiling.rect.height))) - (self.rect.height - height_screen)
                        #if not self.jump:
                        self.vel_y = 0
                        self.fall = False
                    #else: self.fall = True
    def interface(self, dead_screen):
        if self.health > 0:
            game_over = False
            virtual_surface.blit(pygame.image.load(resource_path('images/interfaces/interface_line/healthbar_line.png')), ((27*3-(76*3-1))+(76*3-1)*self.health/self.fullhealth, 2*3))
        if self.weapon == repulsor:
            virtual_surface.blit(pygame.image.load(resource_path('images/interfaces/interface_line/energybar_line.png')), ((24*3-(76*3-1))+(76*3-1)*(self.weapon.efr/self.weapon.fullefr), 11*3))
            #if self.attacking:
            #    self.interface_temp = (77*3)*(len(self.weapon.dzimages[0])-self.dzframe)/len(self.weapon.dzimages[0])
            #elif self.interface_temp < 77*3:
            #    self.interface_temp = (77*3)*(self.weapon.cooldown - self.weapon_cd)/(self.weapon.cooldown)
            #if self.interface_temp > 77*3:
            #    self.interface_temp = 77*3
            #elif self.interface_temp < 0:
            #    self.interface_temp = 0
            #virtual_surface.blit(pygame.image.load(resource_path('images/interfaces/interface_line/firebar_line.png')), ((20*3-(76*3-1))+self.interface_temp, 20*3))
            virtual_surface.blit(pygame.image.load(resource_path('images/interfaces/interface_line/firebar_line.png')), ((20*3-(76*3))+(77*3)*(self.weapon.resource/self.weapon.fullresource), 20*3))
        virtual_surface.blit(self.weapon.interface_image, (0,0))
        virtual_surface.blit(self.interface_image, (0,0)) 
        if self.health <= 0:
            game_over = self.death(dead_screen)
        return game_over
    def death(self, dead_screen):
        current.menu = dead_screen
        game_over = True
        return game_over
    def attack(self):
        if self.start_attack:#self.weapon.resource > player.weapon.resource_nfa:
            self.start_attack = False
            self.dzframe = 0
            #self.weapon_cd = self.weapon.cooldown
            if mouse.posX >= 0:
                self.orientation = 0
            else: 
                self.orientation = 1
            #self.anim = True
            if mouse.pose == 1:
                self.vel_x -= self.weapon.push_strong[0]
                self.vel_y 
            elif mouse.pose == 2:
                self.vel_x -= ((self.weapon.push_strong[0]**2)/2)**(1/2) 
                self.vel_y += ((self.weapon.push_strong[1]**2)/2)**(1/2)
            elif mouse.pose == 3 or mouse.pose == 4:
                self.vel_x
                self.vel_y += self.weapon.push_strong[1]
            elif mouse.pose == 5:
                self.vel_x += ((self.weapon.push_strong[0]**2)/2)**(1/2)
                self.vel_y += ((self.weapon.push_strong[1]**2)/2)**(1/2)
            elif mouse.pose == 6:
                self.vel_x += self.weapon.push_strong[0]
                self.vel_y
            elif mouse.pose == 7:
                self.vel_x += ((self.weapon.push_strong[0]**2)/2)**(1/2) 
                self.vel_y -= ((self.weapon.push_strong[1]**2)/2)**(1/2)
            elif mouse.pose == 8 or mouse.pose == 9:
                self.vel_x 
                self.vel_y -= self.weapon.push_strong[1]
            elif mouse.pose == 10:
                self.vel_x -= ((self.weapon.push_strong[0]**2)/2)**(1/2) 
                self.vel_y -= ((self.weapon.push_strong[1]**2)/2)**(1/2)
        if self.weapon == whip:
            dzpose = self.orientation
        elif self.weapon == repulsor:
            dzpose = mouse.pose-1
            #if (mouse.pose == 1 or mouse.pose == 6) and (self.dzimage == DZRepulsor[mouse.pose-1][0]) and self.image_prioritet <= 4:
            #    self.image_prioritet = 4
            #    self.image = playerAttackRepulsor[0][mouse.pose-1]
            #el
            if self.image_prioritet <= 4:
                self.image_prioritet = 4
                self.image = playerAttackRepulsor[1][mouse.pose-1]
            
        #if self.weapon == hand:
        if animation(self, self.weapon.dzimages[dzpose], speed = self.weapon.dzspeed, repet = 1, clas = "dz", dzpose=dzpose) == "finish":
            self.attacking = False
            self.attackfin = True
        self.dzshow = True
        if self.weapon.resource > 0:
            self.weapon.resource -= self.weapon.resource_spending *FPS/72
        attack(self)
        self.move = True        
    def inventory_append(self, item):
        if len(self.inventory) <= 8:
            self.inventory.append(item)

player = Player(pygame.image.load(resource_path('images/player/playerRight.png')), 0, 0)