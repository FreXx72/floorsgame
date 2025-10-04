from images import *
from parametrs import *
import pygame

class Menu():
    def __init__(self, image):
        self.image = image
        self.button_list = []
        self.slot_list = []
        self.select_item = None
        self.mouse_pressed = False
        self.slot_hovered = False
        self.rect = image.get_rect()
        self.start_x = 0
        self.start_y = 0
        self.limit_bottom = height_screen
        self.have_slot_list = True
        self.scrolling = False
        self.scrolling_speed = 35
        self.pause = False
        self.e_activation = False
    def update(self):
        if self.scrolling:
            self.rect.y += mouse.scroll*self.scrolling_speed
            if self.rect.y > self.start_y:
                self.rect.y = self.start_y
            elif self.rect.bottom < self.limit_bottom:
                self.rect.bottom = self.limit_bottom
        virtual_surface.blit(self.image, self.rect)
        for button in self.button_list:
            if button.update():
                return button.action
        self.slot_hovered = False
        for slot in self.slot_list:
            slot.update()
        if self.select_item:
            virtual_surface.blit(self.select_item.image, (mouse.position[0]-self.select_item.rect.width/2,mouse.position[1]-self.select_item.rect.height/2))
            if not self.slot_hovered and not mouse.keys[0] and self.mouse_pressed:
                self.select_item.old_slot.content = self.select_item
                self.select_item = None
                self.mouse_pressed = False

class Button():
    def __init__(self, images, x, y, menu, action):
        self.images = images
        self.rect = self.images[0].get_rect()
        self.rect.x = x
        self.rect.y = y
        self.start_x = x
        self.start_y = y
        self.action = action
        self.menu = menu
        menu.button_list.append(self)
    def update(self):
        hovered = 0
        if self.rect.collidepoint(mouse.position):
            hovered = 1
            if mouse.keys[0]:
                return True
        virtual_surface.blit(self.images[hovered], self.rect)

class Slot():
    def __init__(self,x,y,width,height,menu):
        self.image = None
        self.imageforslot = False
        self.rect = pygame.Rect(x,y,width,height)
        self.content = None
        self.menu = menu
        if menu.have_slot_list:
            menu.slot_list.append(self)
    def update(self):
        if self.image:
            virtual_surface.blit(self.image, self.rect)
        if self.rect.collidepoint(mouse.position):
            #self.menu.slot_hovered = True
            if mouse.keys[0] and not self.menu.mouse_pressed and self.content:
                self.menu.slot_hovered = True
                self.menu.mouse_pressed = True
                self.menu.select_item = self.content
                self.content.old_slot = self
                self.content = None
            elif not mouse.keys[0] and self.menu.mouse_pressed and self.content == None:
                self.menu.slot_hovered = True
                self.menu.mouse_pressed = False
                self.content = self.menu.select_item
                self.menu.select_item = None
        if self.content:
            if self.imageforslot and self.content.inslot_image:
                virtual_surface.blit(self.content.inslot_image, (self.rect.x+(self.rect.width-self.content.rect.width)/2, self.rect.y+(self.rect.height-self.content.rect.height)/2))
            else:
                virtual_surface.blit(self.content.image, (self.rect.x+(self.rect.width-self.content.rect.width)/2, self.rect.y+(self.rect.height-self.content.rect.height)/2))

class Item():
    def __init__(self, image, name, inslot_image):
        self.name = name
        self.image = image
        self.inslot_image = inslot_image
        self.rect = self.image.get_rect()
        self.old_slot = None
        self.need_resource = False
        self.splitter = 0
        self.belongs = None
        self.recept = ''

        craft_items.append(self)

craft_items = []
weapon_items = []

weapon_repulsoritem = Item(pygame.image.load(resource_path('images/items/repulsor_image.png')), 'repuslor', None)
weapon_repulsoritem.recept = 'battery|electrolizer|-|tube|-|-|repulsor|'
weapon_items.append(weapon_repulsoritem)

testitem = Item(pygame.image.load(resource_path('images/testitem.png')), 'test', pygame.image.load(resource_path('images/icon.png')))
testitem.need_resource = True
testitem.splitter = 2

repulsoritem = Item(pygame.image.load(resource_path('images/items/repulsoritem.png')), 'repulsor', pygame.image.load(resource_path('images/items/repulsoritem_inslot.png')))

tubeitem = Item(pygame.image.load(resource_path('images/items/tubeitem.png')), 'tube', pygame.image.load(resource_path('images/items/tubeitem_inslot.png')))

electrolizeritem = Item(pygame.image.load(resource_path('images/items/electrolizeritem.png')), 'electrolizer', pygame.image.load(resource_path('images/items/electrolizeritem_inslot.png')))
electrolizeritem.need_resource = True

batteryitem = Item(pygame.image.load(resource_path('images/items/batteryitem.png')), 'battery', pygame.image.load(resource_path('images/items/batteryitem_inslot.png')))


class Workbench():
    def __init__(self, image):
        self.image = image
        self.button_list = []
        self.select_item = None
        self.slot_hovered = False
        self.rect = image.get_rect()
        self.mouse_pressed = False
        self.type = 0
        self.have_slot_list = False
        self.slot_for_weapon_content = None
        self.slot_for_weapon = Slot(272*3,16*3,32*3,32*3, self)
        self._1slot = Slot(32*3,136*3,32*3,32*3, self)
        self._2slot = Slot(64*3,136*3,32*3,32*3, self)
        self._3slot = Slot(96*3,136*3,32*3,32*3, self)
        self._4slot = Slot(128*3,136*3,32*3,32*3, self)
        self._5slot = Slot(160*3,136*3,32*3,32*3, self)
        self._6slot = Slot(192*3,136*3,32*3,32*3, self)
        self._7slot = Slot(224*3,136*3,32*3,32*3, self)
        self._8slot = Slot(256*3,136*3,32*3,32*3, self)
        self.inventory_slot_list = [self._1slot, self._2slot, self._3slot, self._4slot, self._5slot, self._6slot, self._7slot, self._8slot]
        self.have_slot_list = True#False
        self.slot_list = []
        self.resource_for_generator = Slot(15*3,55*3,34*3,34*3, self)
        self.generator = Slot(63*3,55*3,34*3,34*3, self)
        self.splitter = Slot(111*3,63*3,18*3,18*3, self)
        self.connector = Slot(143*3,55*3,34*3,34*3, self)
        self.connector_1 = Slot(143*3,23*3,34*3,34*3, self)
        self.connector_2 = Slot(143*3,87*3,34*3,34*3, self)
        self.maker = Slot(223*3,55*3,34*3,34*3, self)
        for slot in self.slot_list:
            slot.image = pygame.image.load(resource_path('images/menu/workbench/slot.png'))
            slot.imageforslot = True
        self.splitter.image = pygame.image.load(resource_path('images/menu/workbench/minislot.png'))
        self.current_slot_list = [self.maker, self.generator, self.connector, self.splitter]
        self.pause = True
        self.e_activation = True
    def update(self):
        #virtual_surface.blit(self.image[self.type], (0,0))
        virtual_surface.blit(self.image, self.rect)
        for button in self.button_list:
            if button.update():
                return button.action
            
        if self.generator.content and self.generator.content.need_resource: 
            if not self.resource_for_generator in self.current_slot_list:
                self.current_slot_list.append(self.resource_for_generator)
        elif self.resource_for_generator in self.current_slot_list: 
            self.current_slot_list.remove(self.resource_for_generator)
        if self.splitter.content and self.splitter.content.splitter > 0:
            if self.splitter.content.splitter == 1 and self.connector in self.current_slot_list and not (self.connector_1 in self.current_slot_list or self.connector_2 in self.current_slot_list):
                self.current_slot_list.append(self.connector_1)
                self.current_slot_list.append(self.connector_2)
                self.current_slot_list.remove(self.connector)
            elif self.splitter.content.splitter == 2 and not (self.connector_1 in self.current_slot_list or self.connector_2 in self.current_slot_list):
                self.current_slot_list.append(self.connector_1)
                self.current_slot_list.append(self.connector_2)
        elif self.connector_1 in self.current_slot_list and (self.connector_1 in self.current_slot_list and self.connector_2 in self.current_slot_list):
            self.current_slot_list.remove(self.connector_1)
            self.current_slot_list.remove(self.connector_2)
        if not ((self.splitter.content and self.splitter.content.splitter > 0) or self.connector in self.current_slot_list):
            self.current_slot_list.append(self.connector)
        
        self.slot_for_weapon_content = self.slot_for_weapon.content
        self.slot_hovered = False
        for slot in self.current_slot_list:
            slot.update()
        for slot in self.inventory_slot_list:
            slot.update()
        self.slot_for_weapon.update()
        if self.select_item:
            virtual_surface.blit(self.select_item.image, (mouse.position[0]-self.select_item.rect.width/2,mouse.position[1]-self.select_item.rect.height/2))
            if not self.slot_hovered and not mouse.keys[0] and self.mouse_pressed:
                self.select_item.old_slot.content = self.select_item
                self.select_item = None
                self.mouse_pressed = False
        #if self.slot_for_weapon.content == None:
        if self.slot_for_weapon_content != self.slot_for_weapon.content:
            if self.slot_for_weapon.content == None and self.select_item == self.slot_for_weapon_content:
                self.sfw_update('delete') #sfw - slot for weapon
            elif self.slot_for_weapon_content == None and self.select_item == None: 
                self.sfw_update('recover')
        self.sfw_update('update')
    def inventory(self,player, open_workbench):
        if open_workbench:
            iteminslots = False
            emptyslot = None
            for item in player.inventory:
                for slot in self.inventory_slot_list:
                    if slot.content == item:
                        iteminslots = True
                    if slot.content == None:
                        emptyslot = slot
                if not iteminslots and emptyslot:
                    emptyslot.content = item
        else:
            player.inventory.clear()
            for slot in self.inventory_slot_list:
                if slot.content:
                    player.inventory.append(slot.content)
    def sfw_update(self, action):
        if action == 'update':
            noweapon = True
            recept = ''
            for slot in self.slot_list:
                if slot.content:
                    recept += slot.content.name
                else:
                    recept += '-'
                recept += '|'
            for weapon in weapon_items:
                if weapon.recept == recept:
                    self.slot_for_weapon.content = weapon
                    noweapon = False
            if noweapon:
                self.slot_for_weapon.content = None
        elif action == 'delete':
            for slot in self.slot_list:
                slot.content = None
        elif action == 'recover':
            for slot in self.slot_list:
                emptyslot = None
                for islot in self.inventory_slot_list:
                    if islot.content == None:
                        emptyslot = islot
                if emptyslot and slot.content:
                    emptyslot.content = slot.content
                    slot.content = None
            for weapon in weapon_items:
                for name, slot in zip(weapon.recept.split('|'), self.slot_list):
                    if name != '-':  
                        #for item in craft_items:
                        #    if name == item.name:
                        #        slot.content = item
                        slot.content = next((item for item in craft_items if item.name == name), None)

            
workbench = Workbench(pygame.image.load(resource_path('images/testverstak.png')))
#workbench_make = Button(workbench_button,272*3,66*3,workbench,'make')

#workbench_menu = Menu(pygame.image.load(resource_path('images/testverstak.png')))

main_menu = Menu(menu[0])

main_menu_play = Button(menu_buttons[0],49,142,main_menu,'start')

main_menu_exit = Button(menu_buttons[1],49,270,main_menu,'exitgame')

current.menu = main_menu

dead_screen = Menu(pygame.image.load(resource_path('images/menu/deadscreen(.png')))

dead_screen_restart = Button(deadscreenbuttons[0], 128*3, 100*3, dead_screen,'restart')

dead_screen_main_menu = Button(deadscreenbuttons[1], 128*3, 120*3, dead_screen,'mainmenu')

dead_screen_esit_game = Button(deadscreenbuttons[2], 128*3, 140*3, dead_screen, 'exitgame')

escape_menu = Menu(menu[1])
escape_menu.start_x = -224*3
escape_menu.start_y = -116*3

escape_menu_resume = Button(escapebuttons[0],17*3,8*3,escape_menu,'resume')

escape_menu_exit = Button(escapebuttons[1],50*3,44*3,escape_menu,'exitgame')

escape_menu_menu = Button(escapebuttons[2],17*3,44*3,escape_menu,'mainmenu')


