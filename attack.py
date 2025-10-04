from parametrs import *
from images import *
from menu import *
def attack(attacker):
    for defender in defenders_list:
        if attacker != defender and attacker.dzrect.colliderect(defender.rect):
            defender.health -= attacker.damage /FPS*48
            if defender.rect.centerx < attacker.rect.centerx:
                if defender.image_prioritet <= 5:
                    defender.image_prioritet = 5
                    defender.image = defender.image_damage[0]
                defender.vel_x -= 1.5
            elif defender.rect.centerx > attacker.rect.centerx:
                if defender.image_prioritet <= 5:
                    defender.image_prioritet = 5
                    defender.image = defender.image_damage[1]
                defender.vel_x += 1.5
            else: 
                defender.image = defender.image_damage[defender.orientation]
defenders_list = []


class Weapon():
    def __init__(self, name, cd, damage, dzimages, eaimages, dzspeed, interface_image): #eaimages - entity attack images #dzimages - damage zone images
        self.typecount = 1
        self.type = 1
        self.name = name
        self.cooldown = cd
        self.damage = damage
        self.push_strong = [0,0]
        self.eaimages = eaimages
        self.ea_anim = True
        self.dzimages = dzimages
        self.dzspeed = dzspeed
        self.interface_image = interface_image
        self.item = None
        self.xcoordinatelist = []
        self.ycoordinatelist = []
        self.sxcoordinatelistfe = [] #for entity
        self.sycoordinatelistfe = []
        self.fullefr = -1 #energy for resource
        self.efr = self.fullefr
        self.efr_spending = 0
        self.fullresource = -1
        self.resource = self.fullresource
        self.resource_spending = 0
        self.resource_nfa = -1#necessary for attack

        self.types_damage = [damage]#
        self.types_push_strong = [[0,0]]#
        self.types_eaimages = [eaimages]#
        self.types_dzimages = [dzimages]#
        self.types_dzspeed = [dzspeed]#
        self.types_xcoordinatelist = []#
        self.types_ycoordinatelist = []#
        self.types_sxcoordinatelistfe = [] #for entity #
        self.types_sycoordinatelistfe = [] #
        self.types_efr_spending = [0] #
        self.types_resource_spending = [0] #
        self.types_resource_nfa = [-1] #necessary for attack #
    def change_type(self):
        self.damage = self.types_damage[self.type-1]
        self.push_strong = self.types_push_strong[self.type-1]
        self.eaimages = self.types_eaimages[self.type-1]
        self.dzimages = self.types_dzimages[self.type-1]
        self.dzspeed = self.types_dzspeed[self.type-1]
        self.xcoordinatelist = self.types_xcoordinatelist[self.type-1]
        self.ycoordinatelist = self.types_ycoordinatelist[self.type-1]
        self.sxcoordinatelistfe = self.types_sxcoordinatelistfe[self.type-1]
        self.sycoordinatelistfe = self.types_sycoordinatelistfe[self.type-1]
        self.efr_spending = self.types_efr_spending[self.type-1]
        self.resource_spending = self.types_resource_spending[self.type-1]
        self.resource_nfa = self.types_resource_nfa[self.type-1]

player_weapon_list = []

hand = Weapon('hand',5 *FPS/72, 3, 0, 0, 1, pygame.image.load(resource_path('images/interfaces/none_interface.png')))

repulsor = Weapon('repulsor',24 * FPS / 48, [5,10,15,10,5], DZRepulsor, playerAttackRepulsor , 0.6, pygame.image.load(resource_path('images/interfaces/repulsor_interface.png')))
repulsor.push_strong = [5, 6]
repulsor.xcoordinatelist = [[69,78,78,78,78],
                            [27,42,57,57,57],
                            [0,9,21,24,30], 
                            [-18,-9,3,6,12], 
                            [-18,-30,-48,-57,-69], 
                            [-27,-42,-84,-99,-117], 
                            [-9,-18,-39,-48,-60], 
                            [-9,0,12,15,21], 
                            [-12,3,15,18,24], 
                            [24,39,54,54,54]]
repulsor.ycoordinatelist = [[24,33,45,48,54],
                            [-6,-15,-36,-45,-57],
                            [-24,-39,-81,-96,-114], 
                            [-24,-39,-81,-96,-114], 
                            [-6,-15,-36,-45,-57],
                            [24,33,45,48,54], 
                            [66,81,96,96,96], 
                            [87,96,96,96,93], 
                            [87,96,96,96,93], 
                            [66,81,96,96,96]]
repulsor.ea_anim = False
player_weapon_list.append(repulsor)
repulsor.item = weapon_repulsoritem
weapon_repulsoritem.belongs = repulsor
repulsor.fullefr = 1000
repulsor.efr = repulsor.fullefr
repulsor.efr_spending = 1
repulsor.fullresource = 100
repulsor.resource = repulsor.fullresource
repulsor.resource_spending = 1.5
repulsor.resource_nfa = 33

whip = Weapon('whip',5 *FPS/72, [0,0,0,1,5,10,10,5,0,0,0.4,0.4,0], DZWhip, playerAttackWhip, 0.54*0 +0.8, pygame.image.load(resource_path('images/interfaces/whip_interface.png')))
whip.xcoordinatelist = [[6,6,-6,-27,-57,-48,87,15,-12,-18,-33,-24,-3],[69,36,30,15,-18,-81,-135,-162,-105,0,72,75,72]]
whip.sxcoordinatelistfe = [[0,0,-6,0,0,0,0,0,-3,-3,0,0,0],[18,18,21,24,0,3,6,24,21,21,21,21,18]]
whip.ycoordinatelist = [[60,63,63,18,-18,-42,-27,-15,-27,-42,-24,9,60],[60,63,63,18,-18,-42,-27,-15,-27,-42,-24,9,60]]
whip.sycoordinatelistfe = [[-6,-6,-6,-3,9,9,6,-6,-3,-3,-6,-6,-6],[-6,-6,-6,-3,9,9,6,-6,-3,-3,-6,-6,-6]]
player_weapon_list.append(whip)

eels_attack = Weapon('eel_attack',30 *FPS/72, [6,3,1], DZEel, None, 0.4, None)
eels_attack.xcoordinatelist = [[-3,-9,-15],
                               [6,3,0]]
eels_attack.ycoordinatelist = [[0,0,0],
                               [0,0,0]]
eels_attack.ea_anim = False

