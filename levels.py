import pygame
import random
#from images import *
#from parametrs import *
from enemys import *
from menu import *

class BackGround():
    def __init__(self, image, x, y):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.start_x = x
        self.start_y = y
        self.speed = 0
        self.frame = 0
    def update(self, player):
        self.old_rect = self.rect.copy()
        OmGY = True
        OmGX = True
        for platform in current.level.platforms:
            if (player.rect.left<platform.rect.right and player.rect.right>platform.rect.left) and not (player.rect.top+player.temp_dy*0-5>=platform.rect.bottom or player.rect.bottom+player.temp_dy*0+5<=platform.rect.top) :#and not player.motion:
                OmGY = False
                #player.vel_y = 0
            if not (player.rect.left+player.temp_dx*0-5>=platform.rect.right or player.rect.right+player.temp_dx*0+5<=platform.rect.left) and (player.rect.top<platform.rect.bottom and player.rect.bottom>platform.rect.top) :#and not player.motion:
                OmGX = False
                #player.vel_x = 0
                #player.temp_dx = 0
                
        """
        if OmGY:
            self.rect.y = -((player.rect.y + player.height) - height_screen + (current.level.floor.rect.height+50))* (height_screen / (height_screen-player.height - (current.level.floor.rect.height+50) - (current.level.ceiling.rect.height+50))) - (self.rect.height - height_screen)
            if self.rect.y - (player.dy + player.vel_y) < 0 - (self.rect.height - height_screen) :
                player.temp_dy *= 0.85*(1 + (height_screen / (height_screen-player.height - (current.level.floor.rect.height+50) - (current.level.ceiling.rect.height+50))))#height_screen / (height_screen-player.height))
                self.rect.y = -(self.rect.height - height_screen)
            elif self.rect.y - (player.dy + player.vel_y) > 0 :
                self.rect.y = 0
        if OmGX:
            self.rect.x = -(player.rect.x-170) / (width_screen-player.width) * width_screen * 1.6
            if self.rect.x - (player.dx + player.vel_y) < 0 - (self.rect.width - width_screen):
                player.temp_dx *= (1 + width_screen/(width_screen-player.width)*0.8)
                self.rect.x = -(self.rect.width - width_screen)
            elif self.rect.x - (player.dx + player.vel_y) > 0:
                player.temp_dx *= (1 + width_screen/(width_screen-player.width)*0.8)
                self.rect.x = 0
        """
        
        if self.rect.bottom - player.temp_dy*0 < height_screen and 0:
            self.rect.bottom = height_screen
            OmGY = False
        elif self.rect.top - player.temp_dy > 0:
            self.rect.y = 0
            OmGY = False

        if self.rect.left - player.temp_dx > 0 or player.rect.left <= 150:
            #player.temp_dx *= (1 + (width_screen/((width_screen-player.width) - 2*150)))
            self.rect.x = 0
            OmGX = False
        elif self.rect.right - player.temp_dx < width_screen or player.rect.right >= width_screen-150:
            #player.temp_dx *= (1 + (width_screen/((width_screen-player.width) - 2*150)))
            self.rect.x = -(self.rect.width - width_screen)
            OmGX = False
        
        if OmGY:
            self.rect.y = -(player.rect.bottom - height_screen + current.level.floor.rect.height)* ((self.rect.height - height_screen) / (height_screen-player.height - (current.level.floor.rect.height) - (current.level.ceiling.rect.height))) - (self.rect.height - height_screen)
            #self.rect.y -= player.temp_dy * (height_screen / ((height_screen-player.height) - (self.rect.bottom-current.level.floor.start_y) - (-self.rect.top+current.level.ceiling.start_y+current.level.ceiling.rect.height)))
            #self.rect.y -= player.temp_dy * (height_screen / ((height_screen-player.height) - (current.level.floor.rect.height) - (current.level.ceiling.rect.height)))
        else: player.temp_dy *= (1 + (height_screen / (height_screen-player.height - 26*3 - 19*3)))#(current.level.floor.rect.height) - (current.level.ceiling.rect.height))))
        if OmGX:
            self.rect.x = -(player.rect.x-150) * ((self.rect.width-width_screen) / ((width_screen-player.width) - 2*150))
            #self.rect.x -= player.temp_dx * (width_screen / ((width_screen-player.width) - 2*150)) 
            #self.rect.x -= player.temp_dx * self.speed
        else: player.temp_dx *= (1 + (width_screen / ((width_screen-player.width) - 2*150)))

    def show(self):
        virtual_surface.blit(self.image, (self.rect.x, self.rect.y))

class Sprite():
    def __init__(self, image, x, y, current_level):
        #self.type = None
        self.level = current_level
        self.image = image
        self.visible = True
        self.image_layer = 0
        self.rect = self.image.get_rect()
        self.rect.x = x 
        self.rect.y = y
        self.start_y = self.rect.y
        self.start_x = self.rect.x
        self.sx = self.rect.x
        self.sy = self.rect.y
        self.interactive = False

        self.frame = 0  
        self.frames = image 
        self.animspeed = 1
        self.anim = False
        self.animnum = 0
        self.animtype = 0
        self.animrepet = -1

        self.dopen = False
        self.ddestination = 0
        self.movetype = 0
        
        self.izrect = self.rect.copy() #interactionzone
        self.activation = 0
        self.button_cd = 0
        #self.cd_update = True
        self.button_cooldown = 0
        current_level.sprites.append(self)
        self.menu = 0
    def update(self):
        self.old_rect = self.rect.copy()
        #self.rect.y -= bg.old_rect.y - bg.rect.y
        self.rect.y = self.start_y + (current.level.bg.rect.y-current.level.bg.start_y)
        self.sy -= self.old_rect.y - self.rect.y
        self.izrect.y -= self.old_rect.y - self.rect.y
        #self.rect.x -= bg.old_rect.x - bg.rect.x
        self.rect.x = self.start_x + (current.level.bg.rect.x-current.level.bg.start_x)
        self.sx -= self.old_rect.x - self.rect.x
        self.izrect.x -= self.old_rect.x - self.rect.x
    def interactive_sprite_update(self, sprite_e_activation):
        self.activation = 0
        if self.izrect.colliderect(player.rect) and player.interaction and not sprite_e_activation and ((player.orientation==0 and player.rect.left <= self.rect.right) or (player.orientation==1 and player.rect.right >= self.rect.left)):
            self.activation = 1
            sprite_e_activation = True
        return sprite_e_activation
    def button_update(self):#, sprite_e_activation):
        self.activation = 0
        self.button_cd -= 1
        if self.button_cd <= 0:
            if self.izrect.colliderect(player.rect) and player.interaction and ((player.orientation==0 and player.rect.left <= self.rect.right) or (player.orientation==1 and player.rect.right >= self.rect.left)):
                self.activation = 1
                self.button_cd = self.button_cooldown *FPS/48
            self.image = self.frames[self.activation]
    def door_update(self, sprite_e_activation):
        if self.rect.colliderect(player.rect) and not self.dopen:
            self.dopen = True
            self.anim = True
            self.animnum = 1
        elif not self.rect.colliderect(player.rect) and self.dopen:
            self.dopen = False
            self.anim = True
            self.animnum = 0
        if self.rect.colliderect(player.rect) and player.interaction and not sprite_e_activation:
            player.motion = True
            sprite_e_activation = True
            player.rect.centerx = self.ddestination[0]
            player.rect.bottom = self.ddestination[1]
            if self.movetype == 1:
                current.level.bg.rect.centerx = self.ddestination[2]
                current.level.bg.rect.bottom = self.ddestination[3]
            elif self.movetype == 2:
                current.level = self.ddestination[2]
                current.level.bg.rect.y = -(player.rect.bottom - height_screen + current.level.floor.rect.height)* ((current.level.bg.rect.height - height_screen) / (height_screen-player.height - (current.level.floor.rect.height) - (current.level.ceiling.rect.height))) - (current.level.bg.rect.height - height_screen)
                current.level.bg.update(player)
                #current.level.bg.show()
            player.move = False
            player.fall = False
            player.jump = False 
            player.temp_dy = 0
            player.temp_dx = 0
            player.vel_y = 0 
            player.vel_x = 0
        else:
            player.motion = False
        return sprite_e_activation
    def tablet_update(self):
        current.menu = self.menu
        current.pause_esc = True
        self.activation = 0
        player.interaction = False
        #if self.activation:
        #    current.pause_esc = True
        #else:
        #    current.pause_esc = False
    def show(self):
        virtual_surface.blit(self.image, (self.sx, self.sy))

def standart_settings_sprite(type, sprite):
    if type == "door":
        sprite.animtype = 1
        sprite.anim = False
        sprite.animrepet = 1
        sprite.level.doors.append(sprite)
    elif type == "escape":
        sprite.visible = False
        sprite.animtype = 1
        sprite.animrepet = 1
        sprite.level.escapelist.append(sprite)

class Level():
    def __init__(self, name, psx, psy):
        self.name = name
        self.sprites = []
        self.sprite_max_layer = []
        self.platforms = []
        self.doors = []
        self.buttons = []  
        self.tablets = []
        self.escapelist = []      
        self.bg = None
        self.floor = None
        self.ceiling = None
        self.escape = None
        self.player_start_x = psx
        self.player_start_y = psy
        self.player_speed = 0
        levellist.append(self)
    def update(self):
        #level_update()
        if self.name == 'train':
            if button1.activation:
                enemy_spawn("Eel", random.randint(kfe.rect.left, kfe.rect.right-11*3), kfe.rect.top-32*3, random.randint(3, 8)/FPS*48, 40, vel_x = random.randint(-10, 20), vel_y = random.random()*-25)    
        elif self.name == 'staffinlob':
            if table_with_repulsor.activation:
                table_with_repulsor.image = Table_with_repulsor[1]
                #self.buttons.remove(table_with_repulsor)
                current.pause_esc = True
                player.interaction = False
                table_with_repulsor.activation = 0
                #player.weapon_slots[1] = repulsor
                #player.weapon = repulsor
                current.menu = workbench
                workbench.inventory(player, True)

levellist = []

startlobby = Level('lobby', 70*3, 161*3-159)
staffroom = Level('staffinlob', 70*3, 540 - 84-159)#54*3+46*3/2, 540 - 84
if 1: #Train level
    train_level = Level('train', 0, 540 - 159 - 57)
    firstBg = BackGround(pygame.image.load(resource_path('images/map/background/testbg.png')), 0, -540)


    #firstBg.speed = SPEED[0] / (width_screen / (firstBg.rect.width - width_screen) + 1)
    #firstBg.speed = (width_screen/((width_screen-player.width) - 2*150)) 
    #train_level.player_speed = SPEED[0] - firstBg.speed
    #train_level.player_speed = 1

    train_level.bg = firstBg
    floor = Sprite(pygame.image.load(resource_path('images/map/platforms/testfloor.png')), 0, height_screen-57, train_level)
    train_level.platforms.append(floor)
    train_level.floor = floor 
    ceiling = Sprite(pygame.image.load(resource_path('images/map/platforms/testceiling.png')), 0, 0-height_screen, train_level)
    train_level.platforms.append(ceiling)
    train_level.ceiling = ceiling

    escape_zone1 = Sprite(pygame.image.load(resource_path('images/menu/escape/escape_menu.png')), 128*3, 214*3-height_screen, train_level)
    standart_settings_sprite('escape', escape_zone1)
    escape_zone1.animspeed = 0.4
    escape_zone1.frames = escape_anim[0]

    escape_zone2 = Sprite(pygame.image.load(resource_path('images/menu/escape/escape_menu.png')), 128*3+192*3, 214*3-height_screen, train_level)
    standart_settings_sprite('escape', escape_zone2)
    escape_zone2.animspeed = 0.4
    escape_zone2.frames = escape_anim[0]

    escape_zone3 = Sprite(pygame.image.load(resource_path('images/menu/escape/escape_menu.png')), 464*3, 150*3-height_screen, train_level)
    standart_settings_sprite('escape', escape_zone3)
    escape_zone3.animspeed = 0.4
    escape_zone3.frames = escape_anim[2]

    escape_zone4 = Sprite(pygame.image.load(resource_path('images/menu/escape/escape_menu.png')), 320*3, 86*3-height_screen, train_level)
    standart_settings_sprite('escape', escape_zone4)
    escape_zone4.animspeed = 0.4
    escape_zone4.frames = escape_anim[1]

    escape_zone5 = Sprite(pygame.image.load(resource_path('images/menu/escape/escape_menu.png')), 128*3, 86*3-height_screen, train_level)
    standart_settings_sprite('escape', escape_zone5)
    escape_zone5.animspeed = 0.4
    escape_zone5.frames = escape_anim[2]

    kfe = Sprite(ContainerForEel[0], 466*3 + 7*3 + 7*3, height_screen-79*3-floor.rect.height, train_level)

    kfe.rect.width -= 7*3*2+7*3*2
    kfe.sx -= 7*3+7*3
    kfe.frames = ContainerForEel
    kfe.anim = True
    kfe.animspeed = 0.45
    train_level.platforms.append(kfe)
    railings1 = Sprite(pygame.image.load(resource_path('images/map/platforms/Railings/testrailings1.png')), 0, 157*3+24*3-height_screen, train_level)
    railings1.rect.height= 5*3
    railings1.sy -= 24*3
    railings1.image_layer = 'max'

    train_level.platforms.append(railings1)
    railings2 = Sprite(pygame.image.load(resource_path('images/map/platforms/Railings/testrailings2.png')), railings1.rect.width, 157*3-height_screen, train_level)
    train_level.platforms.append(railings2)

    door0_1 = Sprite(Door1[1][0], 242*3, - height_screen + 272*3, train_level)
    door0_1.frames = Door1
    standart_settings_sprite('door', door0_1)
    door0_1.animspeed = 1.2
    door0_2 = Sprite(Door1[1][0], 242*3, - height_screen + 272*3 - 160*3, train_level)
    door0_2.frames = Door1
    standart_settings_sprite('door', door0_2)
    door0_2.animspeed = 1.2

    door0_2.movetype = 1
    door0_1.movetype = 1
    door0_2.ddestination = [419, 483, 582, 540]#[419, 483, 582, 540]#door0_1 483
    door0_1.ddestination = [419, 328, 582, 865]#door0_2 302

    doortrain_lob = Sprite(Door2[1][0], -15*3, 92*3, train_level)
    doortrain_lob.frames = Door2
    doortrain_lob.animtype = 1
    doortrain_lob.anim = not True
    doortrain_lob.animrepet = 1
    doortrain_lob.animspeed = 1.2
    train_level.doors.append(doortrain_lob)
    doortrain_lob.movetype = 2
    doortrain_lob.ddestination = [910, 483, startlobby]

    button1 = Sprite(Button1[0], 427*3, - height_screen + 302*3, train_level)
    button1.izrect = pygame.Rect(button1.rect.x-button1.rect.width, button1.rect.y-8*3, button1.rect.width*3, button1.rect.height)
    button1.frames = Button1
    button1.button_cooldown = 30
    train_level.buttons.append(button1)
    
# тут еще надо изменить и в конец поставить чтоб спрайты в список по сообственному уровню помещались
if 1: #Start lobby
    lobbyBg = BackGround(pygame.image.load(resource_path('images/map/background/startlobby.png')), 0,0)  
    startlobby.bg = lobbyBg

    lobby_floor = Sprite(pygame.image.load(resource_path('images/map/platforms/lobby_floor.png')), 0, height_screen-57, startlobby)
    startlobby.platforms.append(lobby_floor)
    startlobby.floor = lobby_floor 
    lobby_ceiling = Sprite(pygame.image.load(resource_path('images/map/platforms/lobby_ceiling.png')), 0, 0, startlobby)
    startlobby.platforms.append(lobby_ceiling)
    startlobby.ceiling = lobby_ceiling

    doorlob_staff = Sprite(Door1[1][0], 444*3-16*3, 79*3, startlobby)
    doorlob_staff.frames = Door1
    standart_settings_sprite('door', doorlob_staff)
    doorlob_staff.animspeed = 1.2
    doorlob_staff.movetype = 2
    doorlob_staff.ddestination = [54*3+46*3/2, 540 - 84, staffroom]

    #doorstaff_lob.ddestination = [startlobby, 444*3+23*3, 79*3+70*3]

    doorlob_train = Sprite(Door3[1][0], 544*3-16*3, 93*3, startlobby)
    doorlob_train.frames = Door3
    standart_settings_sprite('door', doorlob_train)
    doorlob_train.animspeed = 1.2
    doorlob_train.movetype = 2
    doorlob_train.ddestination = [99/2, 540 - 57, train_level]

    rightwalllobby = Sprite(pygame.image.load(resource_path('images/map/platforms/rightwalllobby.png')), lobbyBg.rect.width-12, 0, startlobby)
    startlobby.platforms.append(rightwalllobby)
    leftwalllobby = Sprite(pygame.image.load(resource_path('images/map/platforms/leftwalllobby.png')), 0, 0, startlobby)
    startlobby.platforms.append(leftwalllobby)

    escape_zone7 = Sprite(pygame.image.load(resource_path('images/menu/escape/escape_menu.png')), 224*3, 9*3, startlobby)
    standart_settings_sprite('escape', escape_zone7)
    escape_zone7.animspeed = 0.4
    escape_zone7.frames = escape_anim[4]

    tablet_with_paper_inlobby = Sprite(pygame.image.load(resource_path('images/tablet_with_paper_ontable.png')),275*3,129*3,startlobby)
    tablet_with_paper_inlobby.visible = False
    tablet_with_paper_inlobby.interactive = True
    tablet_with_paper_inlobby.menu = Menu(pygame.image.load(resource_path('images/tablet_with_paper_inlobby.png')))
    tablet_with_paper_inlobby.menu.scrolling = True
    tablet_with_paper_inlobby.menu.rect.x = 50*3
    tablet_with_paper_inlobby.menu.pause = True
    tablet_with_paper_inlobby.menu.e_activation = True
    startlobby.tablets.append(tablet_with_paper_inlobby)

if 1: #staff room in lobby
    
    staffBg = BackGround(pygame.image.load(resource_path('images/map/background/staffroom.png')), 0,0)  
    staffroom.bg = staffBg

    staff_floor = Sprite(pygame.image.load(resource_path('images/map/platforms/staff_floor.png')), 0, height_screen-84, staffroom)
    staffroom.platforms.append(staff_floor)
    staffroom.floor = staff_floor 
    staff_ceiling = Sprite(pygame.image.load(resource_path('images/map/platforms/staff_ceiling.png')), 0, 0, staffroom)
    staffroom.platforms.append(staff_ceiling)
    staffroom.ceiling = staff_ceiling

    doorstaff_lob = Sprite(Door2[1][0], 54*3, 75*3, staffroom)
    doorstaff_lob.frames = Door2
    standart_settings_sprite('door', doorstaff_lob)
    doorstaff_lob.animspeed = 1.2
    doorstaff_lob.movetype = 2
    doorstaff_lob.ddestination = [676+99/2, height_screen-57, startlobby]

    rightwallstaff = Sprite(pygame.image.load(resource_path('images/map/platforms/rightwallstaff.png')), width_screen-108, 0, staffroom)
    staffroom.platforms.append(rightwallstaff)
    leftwallstaff = Sprite(pygame.image.load(resource_path('images/map/platforms/leftwallstaff.png')), 0, 0, staffroom)
    staffroom.platforms.append(leftwallstaff)

    table_with_repulsor = Sprite(pygame.image.load(resource_path('images/map/sprite/staffroom_repulsor/table_with_repulsor.png')), 118*3, 111*3, staffroom)
    table_with_repulsor.izrect = table_with_repulsor.rect
    table_with_repulsor.frames = Table_with_repulsor
    table_with_repulsor.interactive = True
    #staffroom.buttons.append(table_with_repulsor)

    escape_zone6 = Sprite(pygame.image.load(resource_path('images/menu/escape/escape_menu.png')), 188*3, 80*3+4*3, staffroom)
    escape_zone6.sy -= 4*3
    standart_settings_sprite('escape', escape_zone6)
    escape_zone6.animspeed = 0.8
    escape_zone6.animtype = 2
    escape_zone6.frames = escape_anim[3]

for level in levellist:
    for sprite in level.sprites:
        if sprite.image_layer == 'max':
            level.sprite_max_layer.append(sprite)
        #if sprite.type:
        #    standart_settings_sprite(sprite.type, sprite)