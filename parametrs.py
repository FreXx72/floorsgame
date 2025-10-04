import pygame
pygame.init()
FPS = 72#72 # чтоб всегда оставалось кратно 24
#увеличивать только в несколько раз чтобы оставить анимацию бега нормальной
#в анимациях монжно увеличивать

import os
import sys

def resource_path(relative_path):
    """ Получает путь к ресурсу для PyInstaller. """
    try:
        # PyInstaller создает временную папку _MEIPASS для хранения ресурсов
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


clock = pygame.time.Clock()
pygame.display.set_caption("c3pacca")
pygame.display.set_icon(pygame.image.load(resource_path('images/icon.png')))

width_screen = 960
height_screen = 540

#SPEED = [5.5/FPS*48*(1+width_screen/(width_screen-100 -2*150)), 0]

info = pygame.display.Info()
FULLSCREEN_SIZE = (info.current_w, info.current_h)
is_fullscreen = False
screen = pygame.display.set_mode((width_screen, height_screen), pygame.RESIZABLE)
current_size = screen.get_size()
last_size = current_size
virtual_surface = pygame.Surface((width_screen, height_screen))

class Current():
    def __init__(self):
        self.level = None
        self.menu = None
        self.pause_esc = False
current = Current()

class Mouse():
    def __init__(self):
        self.keys = pygame.mouse.get_pressed()
        self.position = pygame.mouse.get_pos()
        self.pose = 0
        self.posX = 0
        self.posY = 0
        self.pressed = False
        self.scroll = 0
    def update(self):
        self.keys = pygame.mouse.get_pressed()
        self.position = pygame.mouse.get_pos()
    def press_update(self):
        if self.keys[0] and not self.pressed:
            self.pressed = True
        elif not self.keys[0] and self.pressed:
            self.pressed = False
mouse = Mouse()

def surface_update(current_size):
    scaled_surface = pygame.transform.scale(virtual_surface, current_size)
    screen.blit(scaled_surface, (0,0))

def allkeys():
    keys = pygame.key.get_pressed()
    return keys


repulsor_cooldown = 0

#отвечающие за прыжок(высоту, скорость)
forjcount = 0.7 /FPS*48
jumpStrong = -7

airbrackingcount = 0.995
saRun = 0.8 #speed animation