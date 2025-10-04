import pygame
#from parametrs import *
#from player import *
#from images import *
from levels import *
#from enemys import *
#from attack import *
from menu import *

current.pause_esc = False
pause_esc_open = False
pause_esc_close = False

game_over = False
play = False

switch = False 

#repulsor_cooldown = 26 * FPS / 48
start_player_width = 100
start_player_height = 159 # у бега 168
player.width = start_player_width
player.height = start_player_height 
start_player_speed = 3.8 / FPS * 48 
player.speed = start_player_speed

player.fullhealth = 100
player.health = player.fullhealth

player.inventory_append(repulsoritem)#testitem
player.inventory_append(electrolizeritem)
player.inventory_append(tubeitem)
player.inventory_append(batteryitem)

player.jump = False
finanimJump = True

defenders_list.append(player)
player.attacking = False



#test = pygame.image.load(resource_path('images/background/testfon.png'))

pygame.mouse.set_visible(False)

dzshow = False

sprite_e_activation = False

current.menu = main_menu
current.level = startlobby
player.rect.x = current.level.player_start_x
player.rect.y = current.level.player_start_y

running = True
player.anim = False

while running:
    mouse.scroll = 0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False      
        elif event.type == pygame.VIDEORESIZE:
            current_size = event.size
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F11:
                is_fullscreen = not is_fullscreen
                if is_fullscreen:
                    last_size = current_size
                    current_size = FULLSCREEN_SIZE
                    screen = pygame.display.set_mode(current_size, pygame.FULLSCREEN)
                else:
                    current_size = last_size
                    screen = pygame.display.set_mode(current_size, pygame.RESIZABLE)
            if event.key == pygame.K_ESCAPE:
                if current.menu and current.menu.pause:# == workbench:
                    current.menu = None
                    current.pause_esc = False
                elif not current.pause_esc:
                    current.pause_esc = True
                    pause_esc_open = True
                    pause_esc_close = False
                    for escapezone in current.level.escapelist:
                        if escapezone.rect.left >= 0 and escapezone.rect.top >= 0 and escapezone.rect.bottom <= current_size[1] and escapezone.rect.right <= current_size[0]:
                            current.level.escape = escapezone
                    current.level.escape.animnum = 0
                    current.level.escape.anim = True
                else: 
                    #current.level.escape.frame = 0
                    pause_esc_close = True
                    current.level.escape.animnum = 1
                    #current.level.escape.sy = current.level.escape.rect.y - 5*3
                    current.level.escape.visible = True
                    current.level.escape.anim = True
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 4: 
                mouse.scroll = 1
            elif event.button == 5: 
                mouse.scroll = -1

    keys = allkeys()
    mouse.update()

    if play:
        if switch:
            current.menu = None
            player.rect.x = current.level.player_start_x
            player.rect.y = current.level.player_start_y
            player.weapon_cd = 10 * FPS/72
            player.vel_x = 0
            player.vel_y = 0
            player.temp_dx = 0 
            player.temp_dy = 0
            #player.speed_multiplier = current.level.player_speed

        if not (player.jump or player.fall):
            player.speed = start_player_speed
        player.move = False
        if not current.pause_esc:
            player.dx += player.vel_x
            player.temp_dx = player.dx
            player.dy += player.vel_y
            player.temp_dy = player.dy

            current.level.bg.update(player)
        for door in current.level.doors:
            sprite_e_activation = door.door_update(sprite_e_activation)
            #door.door_update()
        current.level.bg.show()

        for sprite in current.level.sprites:
            if not current.pause_esc:
                sprite.update()
                if sprite.interactive:
                    sprite_e_activation = sprite.interactive_sprite_update(sprite_e_activation)
            if sprite.visible:
                if sprite.image_layer == 0:
                    if (not current.pause_esc or sprite == current.level.escape) and sprite.anim == True:
                        if sprite.animrepet == -1:
                            if sprite.animtype:
                                if animation(sprite, sprite.frames[sprite.animnum], speed = sprite.animspeed) == "finish":
                                    sprite.anim = False
                            else:
                                if animation(sprite, sprite.frames, speed = sprite.animspeed) == "finish":
                                    sprite.anim = False
                        else:
                            if sprite.animtype:
                                if animation(sprite, sprite.frames[sprite.animnum], speed = sprite.animspeed, repet = sprite.animrepet) == "finish":
                                    sprite.anim = False
                            else:
                                if animation(sprite, sprite.frames, speed = sprite.animspeed, repet = sprite.animrepet) == "finish":
                                    sprite.anim = False
                    else: 
                        sprite.frame = 0
                sprite.show()
        
        current.level.update()
        for tablet in current.level.tablets:
            if tablet.activation:
                tablet.tablet_update()
                
        player.image_prioritet = 0
        player.anim = False
        player.dzshow = False

        for enemy in enemys:
            if not current.pause_esc:
                enemy.update()
                enemy.moving()
            
        mouse.posX = mouse.position[0] - player.rect.centerx
        mouse.posY = mouse.position[1] - player.rect.centery
        if pygame.mouse.get_focused:
            if mouse.posY < (2**(1/2)-1) * mouse.posX and mouse.posY >= -(2**(1/2)-1) * mouse.posX:
                mouse.pose = 1
            elif mouse.posY < -(2**(1/2)-1) * mouse.posX and mouse.posY >= -(2**(1/2)+1) * mouse.posX:
                mouse.pose = 2
            elif mouse.posY < -(2**(1/2)+1) * mouse.posX and mouse.posY <= (2**(1/2)+1) * mouse.posX and mouse.posX >= 0:
                mouse.pose = 3
            elif mouse.posY < -(2**(1/2)+1) * mouse.posX and mouse.posY <= (2**(1/2)+1) * mouse.posX and mouse.posX < 0:
                mouse.pose = 4
            elif mouse.posY > (2**(1/2)+1) * mouse.posX and mouse.posY <= (2**(1/2)-1) * mouse.posX:
                mouse.pose = 5
            elif mouse.posY > (2**(1/2)-1) * mouse.posX and mouse.posY <= -(2**(1/2)-1) * mouse.posX:
                mouse.pose = 6
            elif mouse.posY > -(2**(1/2)-1) * mouse.posX and mouse.posY <= -(2**(1/2)+1) * mouse.posX:
                mouse.pose = 7
            elif mouse.posY > -(2**(1/2)+1) * mouse.posX and mouse.posY >= (2**(1/2)+1) * mouse.posX and mouse.posX < 0:
                mouse.pose = 8
            elif mouse.posY > -(2**(1/2)+1) * mouse.posX and mouse.posY >= (2**(1/2)+1) * mouse.posX and mouse.posX >= 0:
                mouse.pose = 9
            elif mouse.posY < (2**(1/2)+1) * mouse.posX and mouse.posY >= (2**(1/2)-1) * mouse.posX:
                mouse.pose = 10
        
        if not game_over and not current.pause_esc:
            #for door in current.level.doors:
            #    sprite_e_activation = door.door_update(sprite_e_activation)
            for button in current.level.buttons:
                button.button_update()
            

            player.update()

            #print(str(player.rect.centerx) + " " + str(player.rect.bottom))
            #print(str(player.rect) + " " + str(current.level.bg.rect))

            if mouse.keys[0] and player.weapon.resource >= player.weapon.resource_nfa and player.attackfin and not mouse.pressed:
                if player.weapon.typecount > 1 and player.weapon.type != 1:
                    player.weapon.type = 1
                    player.weapon.change_type()
                player.attackfin = False
                player.attacking = True
                player.start_attack = True
            elif player.weapon.typecount >= 2 and mouse.keys[2] and player.weapon.resource >= player.weapon.resource_nfa and player.attackfin and not mouse.pressed:
                if player.weapon.type != 2:
                    player.weapon.type = 2
                    player.weapon.change_type()
                player.attackfin = False
                player.attacking = True
                player.start_attack = True
            if player.attacking:    
                player.attack()
            elif player.weapon.resource < player.weapon.fullresource and player.weapon.efr > 0:
                player.weapon.resource += player.weapon.efr_spending *FPS/72
                player.weapon.efr -= player.weapon.efr_spending *FPS/72

            #Все действия, если действий нет(False), player стоит
            if keys[pygame.K_1]:
                player.weapon = player.weapon_slots[0]
            if keys[pygame.K_2]:
                player.weapon = player.weapon_slots[1]
            if keys[pygame.K_e]:
                player.interaction = True
            else:
                player.interaction = False
                sprite_e_activation = False
            if keys[pygame.K_a] and not keys[pygame.K_d]:
                player.orientation = 1 #1-лево 0-право
                if player.rect.x > 0:
                    player.dx -= player.speed      
                if player.image_prioritet <= 1 and not (player.fall or player.jump or player.vel_y > forjcount):
                    player.image_prioritet = 1
                    player.sy = player.rect.y -4
                    animation(player, playeranimRun[player.orientation], saRun)
                    player.anim = True
                        #player.rect.y -= 9
                player.move = True
            if keys[pygame.K_d] and not keys[pygame.K_a]:
                player.orientation = 0
                if player.rect.x < width_screen - player.width:    
                    player.dx += player.speed
                if player.image_prioritet <= 1 and not (player.fall or player.jump or player.vel_y > forjcount):
                    player.image_prioritet = 1
                    player.sx = player.rect.x + player.dx - 30
                    player.sy = player.rect.y + -4
                    animation(player, playeranimRun[player.orientation], saRun)
                    player.anim = True
                        #player.rect.y -= 9
                player.move = True
            player.notMove = not player.move
            if keys[pygame.K_SPACE] and not player.jump and not player.fall and not sprite_e_activation:
                player.frame = 0
                player.fall = False
                player.jump = True
                count = 0
                finanimJump = False
            if player.jump:
                if not finanimJump:
                    count += 1
                    if player.image_prioritet <= 2:
                        player.image_prioritet = 2
                        player.sx = player.rect.x
                        player.sy = player.rect.y
                        if player.notMove:
                            player.image = playerJump[player.orientation]
                        else: 
                            player.image = playerRorLJump[player.orientation]
                    if count == FPS / 24 *2:
                        player.vel_y = jumpStrong
                        finanimJump = True
                        count = 0
                    player.move = True
                else:
                    player.speed *= airbrackingcount
                    if player.vel_y < 0:
                        player.vel_y += forjcount
                        if player.image_prioritet <= 2:
                            player.image_prioritet = 2
                            #player.sx = player.rect.x
                            #player.sy = player.rect.y
                            if player.notMove:
                                player.image = playerFlight[player.orientation]
                            else: player.image = playerRorlFlight[player.orientation]          
                    else:
                        if player.image_prioritet <= 2:
                            player.image_prioritet = 2
                            player.image = playerAirStop[player.orientation]
                        count += 1
                        if count == FPS / 24 *2:
                            finairstop = True
                            player.jump = False
                            player.fall = True
                    player.move = True
            else:#if not player.jump:#player.fall:
                player.speed *= airbrackingcount
                player.vel_y += forjcount
                if player.fall:#player.vel_y > forjcount:
                    if player.image_prioritet <= 2:
                        player.image_prioritet = 2
                        if player.notMove:
                            player.image = playerFall[player.orientation]
                        else: player.image = playerRorLFall[player.orientation]
                    player.move = True 
            
            if not player.move :
                player.notMove = True
                #player.height = start_player_height
                #player.width = start_player_width
                if player.image_prioritet == 0:
                    player.image = playerNotMove[player.orientation]
                player.frame = 0
        
        player.show()
            
        for enemy in enemys:
            enemy.show()
            if enemy.dzshow:
                enemy.damage_zone_show()
        if player.dzshow:
            player.damage_zone_show()

        for sprite in current.level.sprite_max_layer:
            sprite.show()

        game_over = player.interface(dead_screen)

    if pause_esc_open:
        current.level.escape.visible = True
        if current.level.escape.animtype == 1:
            #current.level.escape.animnum = 0
            if int(current.level.escape.frame) == 0:
                current.level.escape.sy = current.level.escape.rect.y - 5*3
            elif int(current.level.escape.frame) == 1:
                current.level.escape.sy = current.level.escape.rect.y - 9*3
            elif int(current.level.escape.frame) == 2:
                current.level.escape.sy = current.level.escape.rect.y - 5*3
        if not current.level.escape.anim:
            if current.level.escape.animtype == 1:
                current.level.escape.visible = False
                current.level.escape.sy = current.level.escape.rect.y - 5*3
            current.menu = escape_menu
            pause_esc_open = False
            for button in escape_menu.button_list:
                button.rect.x = current.level.escape.rect.x + button.start_x
                button.rect.y = current.level.escape.rect.y + button.start_y
            escape_menu.rect.x = current.level.escape.rect.x + escape_menu.start_x
            escape_menu.rect.y = current.level.escape.rect.y + escape_menu.start_y
    elif pause_esc_close:
        #current.level.escape.anim = True
        #current.level.escape.animnum = 1
        current.menu = None
        if current.level.escape.animtype == 1:
            current.level.escape.visible = True
            if int(current.level.escape.frame) == 0:
                current.level.escape.sy = current.level.escape.rect.y - 5*3
            elif int(current.level.escape.frame) == 1:
                current.level.escape.sy = current.level.escape.rect.y - 9*3
            elif int(current.level.escape.frame) == 2:
                current.level.escape.sy = current.level.escape.rect.y - 5*3
        if not current.level.escape.anim:
            current.level.escape.visible = False
            current.pause_esc = False
            pause_esc_close = False
        
    switch = False
    if current.menu != None:
        pressed_button = current.menu.update()
        if mouse.pressed:
            pressed_button = None
        if current.menu == escape_menu:
            #current.level.escape.show()
            if pressed_button == 'resume':
                pause_esc_close = True
            elif pressed_button == 'mainmenu':
                current.menu = main_menu
                play = False
                current.pause_esc = False
                current.level.escape.visible = False
            elif pressed_button == 'exitgame':
                running = False
        elif current.menu == workbench:
            if workbench.slot_for_weapon.content:
                player.weapon = workbench.slot_for_weapon.content.belongs
            else:
                player.weapon = hand
            player.weapon_slots[0] = player.weapon
            #workbench.update()
            workbench.inventory(player, False)
            """if pressed_button == 'make':
                result = workbench.create()
                for made_weapon in player_weapon_list:
                    if made_weapon.name == result:
                        if player.weapon != None:
                            player.inventory_append(player.weapon.item)
                        player.weapon = made_weapon
                        current.menu = None
                        current.pause_esc = False"""
        elif current.menu == dead_screen:
            if pressed_button == 'restart':
                current.menu = None
                game_over = False
                player.health = player.fullhealth
                player.weapon_cd = 2 * FPS/72
            elif pressed_button == 'mainmenu':
                current.menu = main_menu
                play = False
                game_over = True
                player.health = player.fullhealth
            elif pressed_button == 'exitgame':
                running = False
        elif current.menu == main_menu:
            if pressed_button == 'start':
                play = True
                switch = True
            elif pressed_button == 'exitgame':
                running = False
        if current.menu and current.menu.e_activation:
            if keys[pygame.K_e] and not sprite_e_activation:
                sprite_e_activation = True
                current.menu = None
                current.pause_esc = False
            elif not keys[pygame.K_e] and sprite_e_activation:
                sprite_e_activation = False
        

    #mouse.press_update()
    if mouse.keys[0] and not mouse.pressed:
        mouse.pressed = True
    elif not mouse.keys[0] and mouse.pressed:
        mouse.pressed = False
    virtual_surface.blit(mouse_icon[0], mouse.position)
    surface_update(current_size)
    pygame.display.update()
    clock.tick(FPS)
    #yes
pygame.quit()