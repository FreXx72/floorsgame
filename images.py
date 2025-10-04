import pygame
from parametrs import *


def animation(who, listFrames, speed = 1, repet = -1, clas = "who", dzpose=None):
    if clas == "who":
        if int(who.frame) <= len(listFrames):
          who.image = listFrames[int(who.frame)]
        #who.show(anim_x, anim_y)
        #show(who, anim_x, anim_y)
        #virtual_surface.blit(who.image, (who.sx, who.sy))
        if int(who.frame + speed/FPS*24) > (len(listFrames)-1):
            who.frame = 0
            repet -= 1
            if repet == 0:
                return "finish"
        else :
            who.frame += speed /FPS*24
    if clas == "dz":
        if int(who.dzframe) <= len(listFrames):
          who.dzimage = listFrames[int(who.dzframe)]
          who.dzrect = who.dzimage.get_rect()
          if who.image_prioritet <= 4 and who.weapon.ea_anim:
            who.image_prioritet = 4
            who.image = who.weapon.eaimages[dzpose][int(who.dzframe)]
            who.sx = who.rect.x + who.weapon.sxcoordinatelistfe[dzpose][int(who.dzframe)]
            who.sy = who.rect.y + who.weapon.sycoordinatelistfe[dzpose][int(who.dzframe)]
          who.damage = who.weapon.damage[int(who.dzframe)]
          who.dzrect.x = who.rect.x + who.weapon.xcoordinatelist[dzpose][int(who.dzframe)]
          who.dzrect.y = who.rect.y + who.weapon.ycoordinatelist[dzpose][int(who.dzframe)]

        if int(who.dzframe + speed/FPS*24) > (len(listFrames)-1):#*FPS/24:
            who.dzframe = 0
            repet -= 1
            if repet == 0:
                return "finish"
        else :
            who.dzframe += speed /FPS*24


mouse_icon = [pygame.image.load(resource_path('images/interfaces/mouse_icon/standart_mouse_icon.png')).convert_alpha()]

menu = [pygame.image.load(resource_path('images/menu/main_menu.png')).convert_alpha(),
        pygame.image.load(resource_path('images/menu/escape/escape_menu_fon.png')).convert_alpha()]

menu_buttons = [[pygame.image.load(resource_path('images/menu/buttons/main_menu_play.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/buttons/main_menu_play_hovered.png')).convert_alpha()],
                [pygame.image.load(resource_path('images/menu/buttons/main_menu_exit.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/buttons/main_menu_exit_hovered.png')).convert_alpha()]]

escape_anim = [[[pygame.image.load(resource_path('images/menu/escape/escape_menu_anim1/escape_menu_anim1_1.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim1/escape_menu_anim1_2.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim1/escape_menu_anim1_3.png')).convert_alpha(),
               ],#pygame.image.load(resource_path('images/menu/escape/escape_menu.png')).convert_alpha()],
                [pygame.image.load(resource_path('images/menu/escape/escape_menu_anim1/escape_menu_anim1_3.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim1/escape_menu_anim1_2.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim1/escape_menu_anim1_1.png')).convert_alpha()]],
               [[pygame.image.load(resource_path('images/menu/escape/escape_menu_anim2/escape_menu_anim2_1.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim2/escape_menu_anim2_2.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim2/escape_menu_anim2_3.png')).convert_alpha(),
               ],#pygame.image.load(resource_path('images/menu/escape/escape_menu.png')).convert_alpha()],
                [pygame.image.load(resource_path('images/menu/escape/escape_menu_anim2/escape_menu_anim2_3.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim2/escape_menu_anim2_2.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim2/escape_menu_anim2_1.png')).convert_alpha()]],
               [[pygame.image.load(resource_path('images/menu/escape/escape_menu_anim3/escape_menu_anim3_1.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim3/escape_menu_anim3_2.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim3/escape_menu_anim3_3.png')).convert_alpha(),
               ],#pygame.image.load(resource_path('images/menu/escape/escape_menu.png')).convert_alpha()],
                [pygame.image.load(resource_path('images/menu/escape/escape_menu_anim3/escape_menu_anim3_3.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim3/escape_menu_anim3_2.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim3/escape_menu_anim3_1.png')).convert_alpha()]],
               [[pygame.image.load(resource_path('images/menu/escape/escape_menu_anim4/escape_menu_anim4_1.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim4/escape_menu_anim4_2.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim4/escape_menu_anim4_3.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim4/escape_menu_anim4_4.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim4/escape_menu_anim4_5.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim4/escape_menu_anim4_6.png')).convert_alpha()],
                [pygame.image.load(resource_path('images/menu/escape/escape_menu_anim4/escape_menu_anim4_5.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim4/escape_menu_anim4_4.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim4/escape_menu_anim4_3.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim4/escape_menu_anim4_2.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim4/escape_menu_anim4_1.png')).convert_alpha()]],
               [[pygame.image.load(resource_path('images/menu/escape/escape_menu_anim5/escape_menu_anim5_1.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim5/escape_menu_anim5_2.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim5/escape_menu_anim5_3.png')).convert_alpha(),],
                [pygame.image.load(resource_path('images/menu/escape/escape_menu_anim5/escape_menu_anim5_3.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim5/escape_menu_anim5_2.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/escape_menu_anim5/escape_menu_anim5_1.png')).convert_alpha()]]]

workbench_button = [pygame.image.load(resource_path('images/menu/workbench/make_button.png')).convert_alpha(),
                    pygame.image.load(resource_path('images/menu/workbench/make_button_hovered.png')).convert_alpha()]
Interface = pygame.image.load(resource_path('images/interfaces/standart_interface.png')).convert_alpha()

deadscreenbuttons = [[pygame.image.load(resource_path('images/menu/buttons/deadscreen_restart.png')).convert_alpha(),
                      pygame.image.load(resource_path('images/menu/buttons/deadscreen_restart_hovered.png')).convert_alpha()],
                     [pygame.image.load(resource_path('images/menu/buttons/deadscreen_mainmenu.png')).convert_alpha(),
                      pygame.image.load(resource_path('images/menu/buttons/deadscreen_mainmenu_hovered.png')).convert_alpha()],
                     [pygame.image.load(resource_path('images/menu/buttons/deadscreen_exitgame.png')).convert_alpha(),
                      pygame.image.load(resource_path('images/menu/buttons/deadscreen_exitgame_hovered.png')).convert_alpha()]]

escapebuttons = [[pygame.image.load(resource_path('images/menu/escape/buttons/escapebutton_resume.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/buttons/escapebutton_resume_hovered.png')).convert_alpha()],
                 [pygame.image.load(resource_path('images/menu/escape/buttons/escapebutton_exit.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/buttons/escapebutton_exit_hovered.png')).convert_alpha()],
                 [pygame.image.load(resource_path('images/menu/escape/buttons/escapebutton_menu.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/menu/escape/buttons/escapebutton_menu_hovered.png')).convert_alpha()]]

playerNotMove = [pygame.image.load(resource_path('images/player/playerRight.png')).convert_alpha(),
          pygame.image.load(resource_path('images/player/playerLeft.png')).convert_alpha()
]
playeranimRun = [  [pygame.image.load(resource_path('images/player/playerRightRun/RightRun1.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerRightRun/RightRun2.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerRightRun/RightRun3.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerRightRun/RightRun4.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerRightRun/RightRun5.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerRightRun/RightRun6.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerRightRun/RightRun7.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerRightRun/RightRun8.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerRightRun/RightRun9.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerRightRun/RightRun10.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerRightRun/RightRun11.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerRightRun/RightRun12.png')).convert_alpha()
], 
                    [pygame.image.load(resource_path('images/player/playerLeftRun/LeftRun1.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerLeftRun/LeftRun2.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerLeftRun/LeftRun3.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerLeftRun/LeftRun4.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerLeftRun/LeftRun5.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerLeftRun/LeftRun6.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerLeftRun/LeftRun7.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerLeftRun/LeftRun8.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerLeftRun/LeftRun9.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerLeftRun/LeftRun10.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerLeftRun/LeftRun11.png')).convert_alpha(),
                 pygame.image.load(resource_path('images/player/playerLeftRun/LeftRun12.png')).convert_alpha()
]
]
playerJump = [pygame.image.load(resource_path('images/player/playerJump/NotMove/VerticalJumpRight.png')).convert_alpha(),#надо будет сделать анимации
            pygame.image.load(resource_path('images/player/playerJump/NotMove/VerticalJumpLeft.png')).convert_alpha()]
playerFlight = [pygame.image.load(resource_path('images/player/playerJump/NotMove/FlightRight.png')).convert_alpha(),
            pygame.image.load(resource_path('images/player/playerJump/NotMove/FlightLeft.png')).convert_alpha()]
playerRorLJump = [pygame.image.load(resource_path('images/player/playerJump/RorL/RightJump.png')).convert_alpha(),
            pygame.image.load(resource_path('images/player/playerJump/RorL/LeftJump.png')).convert_alpha()]
playerRorlFlight = [pygame.image.load(resource_path('images/player/playerJump/RorL/RightFlight.png')).convert_alpha(),                  
            pygame.image.load(resource_path('images/player/playerJump/RorL/LeftFlight.png')).convert_alpha()]
playerAirStop = [pygame.image.load(resource_path('images/player/playerJump/airstopRight.png')).convert_alpha(),
            pygame.image.load(resource_path('images/player/playerJump/airstopLeft.png')).convert_alpha()]
playerFall = [pygame.image.load(resource_path('images/player/playerJump/Fall/Rightfall.png')).convert_alpha(), 
            pygame.image.load(resource_path('images/player/playerJump/Fall/Leftfall.png')).convert_alpha()]
playerRorLFall = [pygame.image.load(resource_path('images/player/playerJump/Fall/RorL/fallRight.png')).convert_alpha(),
            pygame.image.load(resource_path('images/player/playerJump/Fall/RorL/fallLeft.png')).convert_alpha()]
"""           
playerLanding = [pigame.image.load(resource_path('images/playerJump/Fall/Landing/landing1'),

]
playerRightLanding = [pigame.image.load(resource_path('images/playerJump/Fall/Landing/rightlanding'),

]
playerLeftLanding = [pigame.image.load(resource_path('images/playerJump/Fall/Landing/leftlanding'),

]
"""

playerDamage = [pygame.image.load(resource_path('images/player/damage/player_damage_Right.png')).convert_alpha(),
                pygame.image.load(resource_path('images/player/damage/player_damage_Left.png')).convert_alpha()]

playerAttackRepulsor = [[pygame.image.load(resource_path('images/Attack/Repulsor/startRepulsorAttack1.png')).convert_alpha(),
                        0,
                        0,
                        0,
                        0,
                        pygame.image.load(resource_path('images/Attack/Repulsor/startRepulsorAttack6.png')).convert_alpha()],
                            [pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorAttack1.png')).convert_alpha(),
                        pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorAttack2.png')).convert_alpha(),
                        pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorAttack3.png')).convert_alpha(),
                        pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorAttack4.png')).convert_alpha(),
                        pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorAttack5.png')).convert_alpha(),
                        pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorAttack6.png')).convert_alpha(),
                        pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorAttack7.png')).convert_alpha(),
                        pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorAttack8.png')).convert_alpha(),
                        pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorAttack9.png')).convert_alpha(),
                        pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorAttack10.png')).convert_alpha()]]
DZRepulsor = [[pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire111.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire112.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire113.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire114.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire115.png')).convert_alpha()],
               [pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire121.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire122.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire123.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire124.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire125.png')).convert_alpha()],
               [pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire13-41.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire13-42.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire13-43.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire13-44.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire13-45.png')).convert_alpha()],
               [pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire13-41.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire13-42.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire13-43.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire13-44.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire13-45.png')).convert_alpha()],
               [pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire151.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire152.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire153.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire154.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire155.png')).convert_alpha()],
               [pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire161.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire162.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire163.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire164.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire165.png')).convert_alpha()],
               [pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire171.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire172.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire173.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire174.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire175.png')).convert_alpha()],
               [pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire18-91.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire18-92.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire18-93.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire18-94.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire18-95.png')).convert_alpha()],
               [pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire18-91.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire18-92.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire18-93.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire18-94.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire18-95.png')).convert_alpha()],
               [pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire1101.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire1102.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire1103.png')).convert_alpha(),
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire1104.png')).convert_alpha(), 
               pygame.image.load(resource_path('images/Attack/Repulsor/RepulsorFire1105.png')).convert_alpha()],
               ]

playerAttackWhip = [[pygame.image.load(resource_path('images/Attack/Whip/playerattack/right/whipAttack1right1.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/right/whipAttack1right2.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/right/whipAttack1right3.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/right/whipAttack1right4.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/right/whipAttack1right5.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/right/whipAttack1right6.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/right/whipAttack1right7.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/right/whipAttack1right8.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/right/whipAttack1right9.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/right/whipAttack1right10.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/right/whipAttack1right11.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/right/whipAttack1right12.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/right/whipAttack1right13.png')).convert_alpha()],
                    [pygame.image.load(resource_path('images/Attack/Whip/playerattack/left/whipAttack1left1.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/left/whipAttack1left2.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/left/whipAttack1left3.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/left/whipAttack1left4.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/left/whipAttack1left5.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/left/whipAttack1left6.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/left/whipAttack1left7.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/left/whipAttack1left8.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/left/whipAttack1left9.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/left/whipAttack1left10.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/left/whipAttack1left11.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/left/whipAttack1left12.png')).convert_alpha(),
                     pygame.image.load(resource_path('images/Attack/Whip/playerattack/left/whipAttack1left13.png')).convert_alpha()]]
DZWhip = [[pygame.image.load(resource_path('images/Attack/Whip/dz/right/dzwhip1right1.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/right/dzwhip1right2.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/right/dzwhip1right3.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/right/dzwhip1right4.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/right/dzwhip1right5.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/right/dzwhip1right6.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/right/dzwhip1right7.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/right/dzwhip1right8.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/right/dzwhip1right9.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/right/dzwhip1right10.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/right/dzwhip1right11.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/right/dzwhip1right12.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/right/dzwhip1right13.png')).convert_alpha()],
          [pygame.image.load(resource_path('images/Attack/Whip/dz/left/dzwhip1left1.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/left/dzwhip1left2.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/left/dzwhip1left3.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/left/dzwhip1left4.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/left/dzwhip1left5.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/left/dzwhip1left6.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/left/dzwhip1left7.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/left/dzwhip1left8.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/left/dzwhip1left9.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/left/dzwhip1left10.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/left/dzwhip1left11.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/left/dzwhip1left12.png')).convert_alpha(),
           pygame.image.load(resource_path('images/Attack/Whip/dz/left/dzwhip1left13.png')).convert_alpha()]]

ContainerForEel = [pygame.image.load(resource_path('images/map/platforms/ContainerForEel/containerforeel1.png')).convert_alpha(),
                   pygame.image.load(resource_path('images/map/platforms/ContainerForEel/containerforeel2.png')).convert_alpha(),
                   pygame.image.load(resource_path('images/map/platforms/ContainerForEel/containerforeel3.png')).convert_alpha(),
                   pygame.image.load(resource_path('images/map/platforms/ContainerForEel/containerforeel4.png')).convert_alpha(),
                   pygame.image.load(resource_path('images/map/platforms/ContainerForEel/containerforeel5.png')).convert_alpha(),
                   pygame.image.load(resource_path('images/map/platforms/ContainerForEel/containerforeel6.png')).convert_alpha(),
                   pygame.image.load(resource_path('images/map/platforms/ContainerForEel/containerforeel7.png')).convert_alpha(),
                   pygame.image.load(resource_path('images/map/platforms/ContainerForEel/containerforeel8.png')).convert_alpha(),
                   pygame.image.load(resource_path('images/map/platforms/ContainerForEel/containerforeel9.png')).convert_alpha()]

Door1 = [[pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_1.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_2.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_3.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_4.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_5.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_6.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_7.png')).convert_alpha()],
         [pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_7.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_6.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_5.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_4.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_3.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_2.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door1/door1anim_1.png')).convert_alpha()]]

Door2 = [[pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_1.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_2.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_3.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_4.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_5.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_6.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_7.png')).convert_alpha()],
         [pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_7.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_6.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_5.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_4.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_3.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_2.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door2/door2anim_1.png')).convert_alpha()]]

Door3 = [[pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_7.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_6.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_5.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_4.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_3.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_2.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_1.png')).convert_alpha()],
         [pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_1.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_2.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_3.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_4.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_5.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_6.png')).convert_alpha(),
          pygame.image.load(resource_path('images/map/sprite/doors/door3/door3anim_7.png')).convert_alpha()]]

EelNotMove = [pygame.image.load(resource_path('images/enemy/Eel/EelRight.png')).convert_alpha(),
              pygame.image.load(resource_path('images/enemy/Eel/EelLeft.png')).convert_alpha()]

EelRun = [[pygame.image.load(resource_path('images/enemy/Eel/Run/EelRunRight1.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/Run/EelRunRight2.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/Run/EelRunRight1.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/EelRight.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/Run/EelRunRight3.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/Run/EelRunRight4.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/Run/EelRunRight3.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/EelRight.png')).convert_alpha()],
          [pygame.image.load(resource_path('images/enemy/Eel/Run/EelRunLeft1.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/Run/EelRunLeft2.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/Run/EelRunLeft1.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/EelLeft.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/Run/EelRunLeft3.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/Run/EelRunLeft4.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/Run/EelRunLeft3.png')).convert_alpha(),
           pygame.image.load(resource_path('images/enemy/Eel/EelLeft.png')).convert_alpha()]]

EelDamage = [pygame.image.load(resource_path('images/enemy/Eel/damage/eel_damage_right.png')).convert_alpha(),
             pygame.image.load(resource_path('images/enemy/Eel/damage/eel_damage_left.png')).convert_alpha()]

DZEel = [[pygame.image.load(resource_path('images/enemy/Eel/Attack/EelRightElectro1.png')).convert_alpha(),
          pygame.image.load(resource_path('images/enemy/Eel/Attack/EelRightElectro2.png')).convert_alpha(),
          pygame.image.load(resource_path('images/enemy/Eel/Attack/EelRightElectro3.png')).convert_alpha()],
          [pygame.image.load(resource_path('images/enemy/Eel/Attack/EelLeftElectro1.png')).convert_alpha(),
          pygame.image.load(resource_path('images/enemy/Eel/Attack/EelLeftElectro2.png')).convert_alpha(),
          pygame.image.load(resource_path('images/enemy/Eel/Attack/EelLeftElectro3.png')).convert_alpha()]]

Button1 = [pygame.image.load(resource_path('images/map/sprite/buttons/button1/button1On.png')).convert_alpha(),
           pygame.image.load(resource_path('images/map/sprite/buttons/button1/button1Off.png')).convert_alpha()]

Table_with_repulsor = [pygame.image.load(resource_path('images/map/sprite/staffroom_repulsor/table_with_repulsor.png')).convert_alpha(),
                       pygame.image.load(resource_path('images/map/sprite/staffroom_repulsor/table_without_repulsor.png')).convert_alpha()]