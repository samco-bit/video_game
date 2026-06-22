from itertools import count
import time

import pygame,sys,os,random
from pygame import draw
from pygame.locals import *
from pygame.transform import scale

#THE GAME WILL BE A WIZARD WAVE FIGHTING ROGUELIKE (ROGUE LIKE IF TIME)
#To Do

#ADD ENEMY NEXT AS WELL AS ENEMY COLLOSIONS, KEEP ROUDNS IN MIND
#COLLISIONS DONE NOW FOLLOW THE TUT ON SPAWNING 

#I MESSED UP MY LEFT AND RIGHT WHEN WRITING THE TWO SERPEATE ENEMIES ITS TO LATE TO FIX IT WHIN TIME LIMIT

#UPGRADES COST KILL AMOUNTS

pygame.init()

BLACK = (0,0,0) #For colorkey
WHITE = (255,255,255)

window = pygame.display
screen = window.set_mode((1000,500))
clock = pygame.time.Clock()

#


pygame.display.set_caption('Rogue Wizards II')
 

#CHECKS TO SEE WHAT KIND OF ANIM TO RUN A WELL AS CONDITIONS FOR ATTACKS
#// CONDITIONALS
facing_right = True
attack_active = False


#basic setup
basic_Font = pygame.font.SysFont('Times New Roman', 60)
small_Font = pygame.font.SysFont('Times New Roman', 40)
options_Font = pygame.font.SysFont('Times New Roman', 25)

#set up and sprites
backroundIMG = pygame.image.load('Images/background.png')
backroundIMG = pygame.transform.scale(backroundIMG,(1000,500))

title_text = basic_Font.render('ROGUE WIZARDS II', False, (255,255,255))
title_rect = title_text.get_rect(center=(500, 70))

start_text = small_Font.render('START', False, (255,255,255))
start_rect = start_text.get_rect(center=(500, 300))

options_text = options_Font.render('OPTIONS', False, (255,255,255))
options_rect = options_text.get_rect(center=(500, 340))

exit_text = options_Font.render('Hit Esc to Exit', False, (255,255,255))
exit_rect = exit_text.get_rect(center=(500, 480))

tut_text = options_Font.render('Controls', False, (255,255,255))
tut_rect = tut_text.get_rect(center=(500, 370))

menu_text = options_Font.render('<- Main Menu', False, (255,255,255))
menu_rect = menu_text.get_rect(center=(100, 30))

move_text = options_Font.render('To move use the <- and -> arrow keys', False, (255,255,255))
move_rect = move_text.get_rect(center=(500, 100))
attack_text = options_Font.render('Hit space to cast fireball', False, (255,255,255))
attack_rect = attack_text.get_rect(center=(500, 150))
attack_text2 = options_Font.render('Hit space and an arrow key (then release) to shoot faster', False, (255,255,255))
attack_rect2 = attack_text2.get_rect(center=(500, 200))

rogue_text = options_Font.render('At the end of a round you will gain a new scroll containing upgrades', False, (255,255,255))
rogue_rect = rogue_text.get_rect(center=(500, 250))
rogue_text2 = options_Font.render('upgrades explained on the scroll see example below', False, (255,255,255))
rogue_rect2 = rogue_text2.get_rect(center=(500, 300))

game_note = options_Font.render('NOTE: you must shoot right once to make lefts collisions work', False, (255,255,255))
game_note_rect = game_note.get_rect(center=(500,350))

upgrades_text = options_Font.render("UPGRADES", False, (255,255,255))
upgrades_rect = upgrades_text.get_rect(center=(500,400))

hold_text = options_Font.render('You must hold down buy to purchase upgrades sometimes', False, (255,255,255))
hold_rect = hold_text.get_rect(center=(500, 450))

cloud_background = pygame.image.load('Images/gameBackground.png')
cloud_background = pygame.transform.scale(cloud_background,(1000,500))

ground_surface = pygame.image.load('Images/groundSurface.png').convert()
ground_surface = pygame.transform.scale(ground_surface, (1000, 500))


#player sprite walk area
player_sprite = pygame.image.load('Images/playerAnim/walk/Walk_1.png').convert_alpha() #image will change to wizard after
player_sprite = pygame.transform.scale(player_sprite, (100,100))


enemy_sprite = pygame.image.load('Images/enemyAnim/enemyWalk/Knight_walk_1.png').convert_alpha() #Placeholder Will become Knight 3
left_enemy = pygame.image.load('Images/enemyAnim/enemyWalk/Left_Knight_1.png').convert_alpha()

boss_sprite = pygame.image.load('Images/boss/Centipede.png').convert_alpha()
boss_sprite = pygame.transform.scale(boss_sprite, (400,400))
boss_rect = boss_sprite.get_rect(center= (800,210)) #the boss will be stationary as the other enemies are still spawning making attacks harder, a jump will be given to the player once the boss arrives

laserWarn = pygame.image.load('Images/bossLaser/warn.png').convert_alpha()
laserWarn = pygame.transform.scale(laserWarn, (80,80))

blast = pygame.image.load('Images/bossLaser/blast.png').convert_alpha()
blast.set_colorkey(BLACK)
blast = pygame.transform.scale(blast, (200,500))

#Upgrades

next_arrow = pygame.image.load('Images/upgrades/cycle/next_arrow.png').convert_alpha()
next_arrow.set_colorkey(WHITE)
next_arrow_rect = next_arrow.get_rect(center=(600,380))

prev_arrow = pygame.image.load('Images/upgrades/cycle/prev_arrow.png').convert_alpha()
prev_arrow.set_colorkey(WHITE)
prev_arrow_rect = prev_arrow.get_rect(center=(450,380))

buy_butt = pygame.image.load('Images/upgrades/buy.png').convert_alpha()
buy_butt.set_colorkey(WHITE)
buy_butt = pygame.transform.scale(buy_butt, (150,150))
buy_butt_rect = buy_butt.get_rect(center=(300,200))

skip_up = pygame.image.load('Images/upgrades/cycle/skip_up.png').convert_alpha()
skip_up = pygame.transform.scale(skip_up, (200,200))
skip_up.set_colorkey(WHITE)
skip_up_rect = skip_up.get_rect(center=(100,200))

speedUP = pygame.image.load("Images/upgrades/speed/speed_1.png").convert_alpha()
speedUP.set_colorkey(WHITE)
speedUP = pygame.transform.scale(speedUP, (400,400))
speedUP_rect = speedUP.get_rect(center=(400,400))

speedUP2 = pygame.image.load("Images/upgrades/speed/speed_2.png").convert_alpha()
speedUP2.set_colorkey(WHITE)
speedUP2 = pygame.transform.scale(speedUP2, (400,400))
speedUP2_rect = speedUP2.get_rect(center=(400,400))

damage_card = pygame.image.load('Images/upgrades/damage_1.png').convert_alpha()
damage_card = pygame.transform.scale(damage_card, (400,400))
damage_card.set_colorkey(WHITE)
damage_card_rect = damage_card.get_rect(center=(400,400))

cost = 5
cost_text = options_Font.render(f'Cost: {cost}', False, (255,255,255))

#game end text
bossSlugHP = 500
boss_health_text = options_Font.render(f"Health: {bossSlugHP}", False, (255,0,0))

congrats_text = basic_Font.render("CONGRATS! YOU WIN!", False, (255,255,255))
playerDeath = 0
player_death_text = basic_Font.render(f"Deaths: {playerDeath}", False, (255,255,255))

shots = 0
shot_text = basic_Font.render(f"Travelled: {shots}px", False, (255,255,255))

#use this to stick charcter to ground once there stuck to ground give them back and fourth freedom, stop off screen and implement first enemy as well as a life system in the top left then consider how cards could be added

#Y at 410 is ground level
#dead = False

#classed sprites
class Wizard(pygame.sprite.Sprite): 
    def __init__(self, x, y, colour): 
        pygame.sprite.Sprite.__init__(self)
        super().__init__()
        self.is_animating = False
        self.x = x
        self.y = y
        self.speed = 0.08
        self.sprites = []
        self.sprites.append(pygame.image.load('Images/playerAnim/walk/Walk_2.png').convert_alpha()) #WALK RIGHT FRAMES
        self.sprites.append(pygame.image.load('Images/playerAnim/walk/Walk_3.png').convert_alpha())
        self.sprites.append(pygame.image.load('Images/playerAnim/walk/Walk_4.png').convert_alpha())
        self.sprites.append(pygame.image.load('Images/playerAnim/walk/Walk_5.png').convert_alpha())
        self.sprites.append(pygame.image.load('Images/playerAnim/walk/Walk_6.png').convert_alpha())
        self.current_sprite = 0

        self.sprites_left = []
        self.sprites_left.append(pygame.image.load('Images/playerAnim/walk/Left_walk_1.png').convert_alpha()) #WALK LEFT FRAMES
        self.sprites_left.append(pygame.image.load('Images/playerAnim/walk/Left_walk_2.png').convert_alpha())
        self.sprites_left.append(pygame.image.load('Images/playerAnim/walk/Left_walk_3.png').convert_alpha())
        self.sprites_left.append(pygame.image.load('Images/playerAnim/walk/left_walk_4.png').convert_alpha())
        self.sprites_left.append(pygame.image.load('Images/playerAnim/walk/left_walk_5.png').convert_alpha())
        self.sprites_left.append(pygame.image.load('Images/playerAnim/walk/left_walk_6.png').convert_alpha())
        self.current_left_sprite = 0

        self.basic_fire = []
        self.basic_fire.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_1.png').convert_alpha()) #BASIC FIRE ATTACK FRAMES
        self.basic_fire.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_2.png').convert_alpha())
        self.basic_fire.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_3.png').convert_alpha())
        self.basic_fire.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_4.png').convert_alpha())
        self.basic_fire.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_5.png').convert_alpha())
        self.basic_fire.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_6.png').convert_alpha())
        self.basic_fire.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_7.png').convert_alpha())
        self.basic_fire.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_8.png').convert_alpha())
        self.current_fire_sprite = 0

        self.basic_fire_left = []
        self.basic_fire_left.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_left_1.png').convert_alpha())
        self.basic_fire_left.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_left_2.png').convert_alpha())
        self.basic_fire_left.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_left_3.png').convert_alpha())
        self.basic_fire_left.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_left_4.png').convert_alpha())
        self.basic_fire_left.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_left_5.png').convert_alpha())
        self.basic_fire_left.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_left_6.png').convert_alpha())
        self.basic_fire_left.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_left_7.png').convert_alpha())
        self.basic_fire_left.append(pygame.image.load('Images/playerAnim/attack/firebolt/Fire_attack_left_8.png').convert_alpha())
        self.current_fire_left_sprite = 0

        self.image = self.sprites[self.current_sprite] #Right anim
        self.image.set_colorkey(BLACK)

        self.image = self.sprites_left[self.current_left_sprite] #left anim
        self.image.set_colorkey(BLACK)

        self.image = self.basic_fire[self.current_fire_sprite]
        self.image.set_colorkey(BLACK)
        
        self.image = self.basic_fire_left[self.current_fire_left_sprite]
        self.image.set_colorkey(BLACK)


        #NOT NEEDED BUT MAYBE RETURN TO
        #self.rect = self.image.get_rect(midbottom = (self.x, self.y))
        #self.rect = pygame.Rect(x,y,100,100)



    def animate(self):
        self.is_animating = True

    def updateRight(self):
        global shots
        shots += 1
       # print(shots)
        if self.is_animating == True:
            self.current_sprite += 0.003
            self.image.set_colorkey(BLACK)
            if self.current_sprite >= len(self.sprites):
                self.current_sprite = 0
                self.is_animating = False

            self.image = self.sprites[int(self.current_sprite)]

    def updateLeft(self):
        global shots
        shots += 1
       # print(shots)
        if self.is_animating == True:
            self.current_left_sprite += 0.003
            self.image.set_colorkey(BLACK)
            if self.current_left_sprite >= len(self.sprites_left):
                self.current_left_sprite = 0
                self.is_animating = False
            self.image = self.sprites_left[int(self.current_left_sprite)]

    def fireAttack(self):
        if facing_right == True:
            if self.is_animating == True:
                self.current_fire_sprite += 0.002
                self.image.set_colorkey(BLACK)
                if self.current_fire_sprite >= len(self.basic_fire):
                    self.current_fire_sprite = 0
                    self.is_animating = False
                self.image = self.basic_fire[int(self.current_fire_sprite)]

        else:
            if self.is_animating == True:
                self.current_fire_left_sprite += 0.002
                self.image.set_colorkey(BLACK)
                if self.current_fire_left_sprite >= len(self.basic_fire_left):
                    self.current_fire_left_sprite = 0
                    self.is_animating = False
                self.image = self.basic_fire_left[int(self.current_fire_left_sprite)]
    
    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
        self.rect = pygame.Rect(self.x,self.y,100,100)

    def getBox(self):
        player_rect = player_sprite.get_rect(midbottom = (self.x, self.y))
        #print(player_rect) #testing
        return player_rect

    def moveRight(self):
        self.x += self.speed
    
    def moveLeft(self):
        self.x -= self.speed

    def speedChange(self):
        self.speed = 0.3

    def speedChange2(self):
        self.speed = 1

class Fireball(pygame.sprite.Sprite):
    def __init__(self, x, y, colour): #add width and hieght?
        super().__init__()
        self.x = x
        self.y =y

        self.is_animating = False

        self.basic_shot = []
        self.basic_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_fire_1.png').convert_alpha())
        self.basic_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_fire_2.png').convert_alpha())
        self.basic_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_fire_3.png').convert_alpha())
        self.basic_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_fire_4.png').convert_alpha())
        self.basic_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_fire_5.png').convert_alpha())
        self.basic_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_fire_6.png').convert_alpha())
        self.basic_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_fire_7.png').convert_alpha())
        self.basic_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_fire_8.png').convert_alpha())
        self.basic_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_fire_9.png').convert_alpha())
        self.basic_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_fire_10.png').convert_alpha())
        self.basic_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_fire_11.png').convert_alpha())
        self.basic_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_fire_12.png').convert_alpha())
        self.current_basic_shot = 0

        self.image = self.basic_shot[self.current_basic_shot]
        self.image.set_colorkey(BLACK)

        self.basic_left_shot = []
        self.basic_left_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_left_fire_1.png').convert_alpha())
        self.basic_left_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_left_fire_2.png').convert_alpha())
        self.basic_left_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_left_fire_3.png').convert_alpha())
        self.basic_left_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_left_fire_4.png').convert_alpha())
        self.basic_left_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_left_fire_5.png').convert_alpha())
        self.basic_left_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_left_fire_6.png').convert_alpha())
        self.basic_left_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_left_fire_7.png').convert_alpha())
        self.basic_left_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_left_fire_8.png').convert_alpha())
        self.basic_left_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_left_fire_9.png').convert_alpha())
        self.basic_left_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_left_fire_10.png').convert_alpha())
        self.basic_left_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_left_fire_11.png').convert_alpha())
        self.basic_left_shot.append(pygame.image.load('Images/playerAnim/attack/firebolt/thrown/Projectile_left_fire_12.png').convert_alpha())
        self.current_basic_left_shot = 0

        self.image = self.basic_left_shot[self.current_basic_left_shot]
        self.image.set_colorkey(BLACK)



    def draw(self,screen):
       screen.blit(self.image, (self.x, self.y))


    def animate(self):
        self.is_animating = True


    def getBox(self):
        fireball_rect = self.image.get_rect(midbottom = (self.x, self.y))
        return fireball_rect

    def shoot(self):
        if self.is_animating == True:
            self.x += 0.3
            self.current_basic_shot += 0.01
            self.image.set_colorkey(BLACK)
            if self.current_basic_shot >= len(self.basic_shot):
                self.current_basic_shot = 0
                self.is_animating = False
            self.image = self.basic_shot[int(self.current_basic_shot)]

    def shootLeft(self):
        if self.is_animating == True:
            self.image.set_colorkey(BLACK)
            self.x -= 0.3
            self.current_basic_left_shot += 0.01
            self.image.set_colorkey(BLACK)
            if self.current_basic_left_shot >= len(self.basic_left_shot):
                self.current_basic_left_shot = 0
                self.is_animating == False
                self.image.set_colorkey(BLACK)
            self.image = self.basic_left_shot[int(self.current_basic_left_shot)]


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, colour):
        super().__init__()
        self.x = x
        self.y = y
        self.image = enemy_sprite
        self.image.set_colorkey(BLACK)

        self.walk = []
        self.walk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Knight_walk_1.png').convert_alpha())
        self.walk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Knight_walk_2.png').convert_alpha())
        self.walk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Knight_walk_3.png').convert_alpha())
        self.walk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Knight_walk_4.png').convert_alpha())
        self.walk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Knight_walk_5.png').convert_alpha())
        self.walk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Knight_walk_6.png').convert_alpha())
        self.walk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Knight_walk_7.png').convert_alpha())
        self.walk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Knight_walk_8.png').convert_alpha())

        self.current_walk = 0

        self.image = self.walk[self.current_walk]
        self.image.set_colorkey(BLACK)

        self.speed = 0.06

    def speedChange(self, speedGiven):
        self.speed =speedGiven

    def animate(self):
        self.is_animating = True

    def updateRight(self):
        if self.is_animating == True:
            self.current_walk += 0.005
            self.image.set_colorkey(BLACK)
            if self.current_walk >= len(self.walk):
                self.current_walk = 0
                self.is_animating = False
            self.image = self.walk[int(self.current_walk)]


    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def getBox(self):
        enemy_rect = self.image.get_rect(midbottom = (self.x, self.y))
        return enemy_rect

    def glideRight(self):
        self.x += self.speed
    

class leftEnemy(pygame.sprite.Sprite):
    def __init__(self, x, y, colour):
        super().__init__()
        self.x = x
        self.y = y
        self.colour = colour

        self.image = left_enemy

        self.leftWalk = []
        self.leftWalk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Left_Knight_1.png').convert_alpha())
        self.leftWalk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Left_Knight_2.png').convert_alpha())
        self.leftWalk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Left_Knight_3.png').convert_alpha())
        self.leftWalk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Left_Knight_4.png').convert_alpha())
        self.leftWalk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Left_Knight_5.png').convert_alpha())
        self.leftWalk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Left_Knight_6.png').convert_alpha())
        self.leftWalk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Left_Knight_7.png').convert_alpha())
        self.leftWalk.append(pygame.image.load('Images/enemyAnim/enemyWalk/Left_Knight_8.png').convert_alpha())

        self.current_left_walk = 0

        self.image = self.leftWalk[self.current_left_walk]
        self.image.set_colorkey(BLACK)

        self.speed = 0.06
    
    def speedChange(self,speedGiven):
        self.speed = speedGiven

    def draw(self,screen):
        screen.blit(self.image,(self.x,self.y))

    def animate(self):
        self.is_animating = True

    def updateLeft(self):
        if self.is_animating:
            self.current_left_walk += 0.005
            self.image.set_colorkey(BLACK)
            if self.current_left_walk>= len(self.leftWalk):
                self.current_left_walk = 0
                self.is_animating = False
            self.image = self.leftWalk[int(self.current_left_walk)]
    
    def glideLeft(self):
        self.x -= self.speed

    def getBoxLeft(self):
        left_enemy_rect = self.image.get_rect(center=(self.x,self.y))
        return left_enemy_rect


class bossSlug(pygame.sprite.Sprite):
    def __init__(self, x, y, colour):
        self.x = x
        self.y = y
        self.colour = colour
        self.image = boss_sprite
        self.image.set_colorkey(BLACK)

        self.attack = []
        self.attack.append(pygame.image.load('Images/boss/atk/attack_1.png').convert_alpha())
        self.attack.append(pygame.image.load('Images/boss/atk/attack_2.png').convert_alpha())
        self.attack.append(pygame.image.load('Images/boss/atk/attack_3.png').convert_alpha())
        self.attack.append(pygame.image.load('Images/boss/atk/attack_4.png').convert_alpha())
        self.attack.append(pygame.image.load('Images/boss/atk/attack_5.png').convert_alpha())
        self.attack.append(pygame.image.load('Images/boss/atk/attack_6.png').convert_alpha())
        self.current_attack = 0

        self.image = self.attack[self.current_attack]
        self.image.set_colorkey(BLACK)
        
        self.animSpeed = 0.015
    
        self.speed = 0.10

    def draw(self,screen):
        self.image = pygame.transform.scale(self.image, (200,200))
        self.image.set_colorkey(BLACK)
        screen.blit(self.image,(self.x,self.y))

    def animate(self):
        self.is_animating = True

    def basic(self):
        if self.is_animating == True:
            self.current_attack += self.animSpeed
            self.image.set_colorkey(BLACK)
            if self.current_attack >= len(self.attack):
                self.current_attack = 0
                self.is_animating = False
            self.image = self.attack[int(self.current_attack)]

    def chargeAttack(self):
        self.x -= self.speed


    def getBox(self):
        boss_rect = self.image.get_rect(center= (self.x,self.y))
        return boss_rect

    def laserAttack(self): #class od its own
        pass #choose three random locations, blit a warning there then have a laser shoot up from the warned area


class randLas(pygame.sprite.Sprite):
    def __init__(self, x, y, colour):
        self.x = x
        self.y = y
        self.colour = colour
        self.image = laserWarn
        self.image.set_colorkey(colour)
        
        self.blink = []  #added multiple times to make laser blast take longer
        self.blink.append(pygame.image.load('Images/bossLaser/warn.png').convert_alpha())
        self.blink.append(pygame.image.load('Images/bossLaser/blink_out.png').convert_alpha())
        self.blink.append(pygame.image.load('Images/bossLaser/warn.png').convert_alpha())
        self.blink.append(pygame.image.load('Images/bossLaser/blink_out.png').convert_alpha())
        self.blink.append(pygame.image.load('Images/bossLaser/warn.png').convert_alpha())
        self.blink.append(pygame.image.load('Images/bossLaser/blink_out.png').convert_alpha())
        self.blink.append(pygame.image.load('Images/bossLaser/warn.png').convert_alpha())
        self.blink.append(pygame.image.load('Images/bossLaser/blink_out.png').convert_alpha())


        self.current_blink = 0
        self.image = self.blink[self.current_blink]


    def draw(self,screen):
        #self.x = random.randint(100,400)
        screen.blit(self.image, (self.x,self.y))


    def animate(self):
        self.is_animating = True

    def blinkAnim(self):
        global laserFired #assitance via mr. smith and gemini
        if self.is_animating == True:
            if laserFired == True:
                laser.x = random.randint(100,900)#fireWiz.x 

                laserFired = False
            self.current_blink += 0.005
            self.image.set_colorkey(WHITE)  
            if self.current_blink >= len(self.blink):
                self.current_blink = 0
                self.is_animating = False
            self.image = self.blink[int(self.current_blink)]
            if self.current_blink == 7.999999999999852: #this activates the laser
                #print("test")
                laserFired = True

class laserBoom(pygame.sprite.Sprite):
    def __init__(self,x,y,colour):
        self.x = x
        self.y = y
        self.colour = colour
        self.image = blast
        
    def draw(self, screen):
        global drawlaser
        if drawlaser == True:
                global countdown
                screen.blit(self.image, (self.x,self.y))
                countdown -= 1
                #print(countdown)
                if countdown == -5000:
                    drawlaser = False
                    countdown = 1

#                if countdown <= -2:
 #                   countdown = 1
  #                drawlaser = False
    def getBox(self):
        laser_rect = self.image.get_rect(center= (self.x,self.y))
        return laser_rect


    def laserBlast(self):
        global drawlaser
        if laserFired == True:
            #print("boom")
            drawlaser = True


#            print("this part happened")
            
#game screen detectector
game_active = False
tut_active = False #if tutoiral is made
upgrades_active = False
slugDeath = False

#sprite groups
fireballGroup = pygame.sprite.Group()
leftFireballGroup = pygame.sprite.Group()
enemyGroup = pygame.sprite.Group()
enemyGroup = pygame.sprite.Group()
leftEnemyGroup = pygame.sprite.Group()
bossGroup = pygame.sprite.Group()

#class create
fireWiz = Wizard(300,315,BLACK)
Knight = Enemy(0,315,BLACK)
leftKnight = leftEnemy(950,315,BLACK)
slug = bossSlug(800,220,BLACK) #add a dash that loops the slug making use of jump ability for player
laser = randLas(-100,410, WHITE)
laserIMG = laserBoom(-100,-80,BLACK)
#USE FIRE WIZ.X AND .Y to Attack the fireball to player once its in group rerfrence the space alien code
#will happen in the while


#main loop

#enemy hps
testHP = 3
enemyHP = 3 #one that comes from rights side - listed as left enemy
test = 1 #this makes the knight appear via group
enemyDeathTotal = 0
damage = 1
playerDeath = 0

buffer = 0 #upgarde
#conditonals for upgrades 
speedUpgrade1 = False
speedUpgrade2 = False
damageUpgrade = False
bossActive = False
skipUpgrade = False

#Laser Stuff
drawlaser = False
global laserFired
laserFired = False
countdown = 1

#Display death total // currency
money = options_Font.render(f'Kill Currency: {enemyDeathTotal}', False, (212,175,55))
money_rect = money.get_rect(center= (500, 100))

upgradesRemaining = 3
upgradesLeft_text = options_Font.render(f'Upgrades Remaining: {upgradesRemaining}', False, (255,255,255))

#copied from juice to here
#sounds
pygame.mixer.init(44100, -16, 2, 2048)  
background = pygame.mixer.music.load('music/background.wav')
pygame.mixer.music.play(-1, 0.0)

fireSound = pygame.mixer.Sound('music/fireball.mp3')
fireSound.set_volume(10)

moneySound = pygame.mixer.Sound('music/money.mp3')
moneySound.set_volume(10000000) #this does'nt effetc it much I just wanted to add a large number

laserSound = pygame.mixer.Sound('music/laser.mp3')

while True:
    keys = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        
            #ad
        if event.type == KEYDOWN:
            if event.key == K_UP:
                if game_active == True:
                    pass
                    print("jump") #hitbox issues madethis not a feature

            if event.key == K_ESCAPE:
                if game_active == True:
                    game_active = False
                else:
                    pygame.quit()
                    sys.exit()

        if event.type == MOUSEBUTTONDOWN:
            if start_rect.collidepoint(event.pos):
                game_active = True
                screen.blit(start_text,start_rect) #Was just messing around this one blit SOMEHOW fixes collisions being allowed while the game is active


            if tut_rect.collidepoint(event.pos):
                tut_active = True
            if upgrades_rect.collidepoint(event.pos):
                upgrades_active = True


            if menu_rect.collidepoint(event.pos):
                tut_active = False
                game_active = False
                upgrades_active = False

    if game_active == False:
        if tut_active == False:
            screen.blit(backroundIMG,(0,0))
            screen.blit(title_text, title_rect)
            screen.blit(start_text, start_rect)
            screen.blit(options_text, options_rect)  
            screen.blit(tut_text, tut_rect)
            screen.blit(upgrades_text, upgrades_rect)
            screen.blit(exit_text, exit_rect)
            if upgrades_active:
                screen.fill((0,0,0))
                screen.blit(hold_text, hold_rect)
                if not speedUpgrade1:
                    screen.blit(speedUP, (350,40))
                if speedUpgrade2:
                   screen.blit(speedUP2, (350, 40))
                   screen.blit(skip_up, skip_up_rect)
                if damageUpgrade:
                    screen.blit(damage_card, (350, 40))
                screen.blit(menu_text,menu_rect)
                screen.blit(money,money_rect)
                screen.blit(upgradesLeft_text, (350,350))
                screen.blit(upgradesLeft_text, (350,350))
                screen.blit(cost_text, (280, 250))
               #screen.blit(next_arrow,next_arrow_rect) #Removes but wouldve been implement to cycle cards
               #screen.blit(prev_arrow,prev_arrow_rect)
                screen.blit(buy_butt,buy_butt_rect)
                if event.type == MOUSEBUTTONDOWN:

                    if skip_up_rect.collidepoint(event.pos):
                       #
                       # print("upgrade 2 skipped")
                        speedUpgrade2 = False
                        damageUpgrade = True
                        if not skipUpgrade:
                            skipUpgrade = True
                            cost += 5
                            upgradesRemaining -= 1
                            upgradesLeft_text = options_Font.render(f'Upgrades Remaining: {upgradesRemaining}', False, (255,255,255))
                            money = options_Font.render(f'Kill Currency: {enemyDeathTotal}', False, (212,175,55))
                            cost_text = options_Font.render(f'Cost: {cost}', False, (255,255,255))
                            skipUpgrade = True
                
                    try:
                        if buy_butt_rect.collidepoint(event.pos):
                            if not speedUpgrade1:
                                if enemyDeathTotal >= 5: #meant to be 5
                                    moneySound.play()
                                    enemyDeathTotal -= 5
                                 #   print("bought speed 1")
                                    upgradesRemaining -= 1
                                    cost += 10
                                    upgradesLeft_text = options_Font.render(f'Upgrades Remaining: {upgradesRemaining}', False, (255,255,255))
                                    money = options_Font.render(f'Kill Currency: {enemyDeathTotal}', False, (212,175,55))
                                    cost_text = options_Font.render(f'Cost: {cost}', False, (255,255,255))
                                #print(upgradesRemaining)
                                    fireWiz.speedChange()
                                    speedUpgrade1 = True
                                    speedUpgrade2 = True
                                    buffer += 1
                                   # print(buffer)
                            if speedUpgrade2:
                                if enemyDeathTotal >= 15: #15
                                    if buffer == 50:
                                        moneySound.play()
                                        #print("bouth speed 2")
                                        upgradesRemaining -= 1
                                        enemyDeathTotal -= 15
                                        cost += 5
                                        upgradesLeft_text = options_Font.render(f'Upgrades Remaining: {upgradesRemaining}', False, (255,255,255))
                                        money = options_Font.render(f'Kill Currency: {enemyDeathTotal}', False, (212,175,55))
                                        cost_text = options_Font.render(f'Cost: {cost}', False, (255,255,255))
                                        fireWiz.speedChange2()
                                        speedUpgrade2 = False
                                        damageUpgrade = True
                                        buffer = 0
                                    else:
                                        buffer += 1
                                        #print(buffer)
                            if damageUpgrade:
                                if enemyDeathTotal >= 20:
                                    if buffer == 50:
                                        moneySound.play()
                                        #print("STRNGHT UP")
                                        upgradesRemaining -= 1
                                        enemyDeathTotal -= 20
                                        cost += 5
                                        upgradesLeft_text = options_Font.render(f'Upgrades Remaining: {upgradesRemaining}', False, (255,255,255))
                                        money = options_Font.render(f'Kill Currency: {enemyDeathTotal}', False, (212,175,55))
                                        cost_text = options_Font.render(f'Cost: {cost}', False, (255,255,255))
                                        damage += 10
                                        damageUpgrade = False
                                        bossActive = True
                                    else:
                                        buffer += 1
                                       # print(buffer)
                            #this was moved up x. y need change
                            else:
                                pass
                    except:
                        pass
            if slugDeath == True:
                screen.fill((0,0,0))
                screen.blit(congrats_text, (100,100))
                if playerDeath == 0:
                    player_death_text = basic_Font.render("Rank: Wizard Master (0 deaths)", False, (255,255,255))
                elif playerDeath >= 1 and playerDeath <= 2:
                    player_death_text = basic_Font.render(f"Rank: Elder - Deaths: {playerDeath}", False, (255,255,255))
                elif playerDeath >= 3 and playerDeath <= 7:
                    player_death_text = basic_Font.render(f"Rank: Average - Deaths: {playerDeath}", False, (255,255,255))
                elif playerDeath >= 8:
                    player_death_text = basic_Font.render(f"Rank: Apprentice - Deaths: {playerDeath}", False, (255,255,255))

                screen.blit(player_death_text, (100,200))
                shot_text = basic_Font.render(f"Travelled: {shots}px", False, (255,255,255))
                screen.blit(shot_text, (100,300))
                screen.blit(exit_text,exit_rect)
                

        else:
            #move all rects of screen #wasnt needed
            screen.fill((0,0,0))
            screen.blit(move_text, move_rect)
            screen.blit(attack_text, attack_rect)
            screen.blit(attack_text2, attack_rect2)
            screen.blit(rogue_text, rogue_rect)
            screen.blit(rogue_text2, rogue_rect2)
            screen.blit(menu_text, menu_rect)
            screen.blit(game_note,game_note_rect)
    else:
        screen.fill((0,0,0))
        screen.blit(cloud_background, (0,0))
        #screen.blit(ground_surface, (0,410)) #will come back if jump implemented as upgrade 
        screen.blit(money,money_rect)  
        screen.blit(menu_text,menu_rect)
        
        #Animates the player as they move left to right
         
        #move all this into boss active when complete 
#        laser.draw(screen)
 #       laser.animate()
  #      laser.blinkAnim() #current issue in need of replacement is the laser spawning on the player too quikly 
   #     laserIMG.laserBlast()
    #    laserIMG.x = laser.x - 50
     #   laserIMG.draw(screen)
        
        if bossActive == True: #REVIEW THIS AREA
            slug.draw(screen)
            slug.animate()
            slug.basic()
            screen.blit(boss_health_text, (850,450))
            #slug.chargeAttack()
            if slug.getBox().x == fire1.getBox().x: 
               # print("collide")
                fire1.kill() 
                fire1.x = fireWiz.x
                bossSlugHP -= damage
                boss_health_text = options_Font.render(f"Health: {bossSlugHP}", False, (255,0,0))
               # print(bossSlugHP)

            if bossSlugHP <= 0:
               # print("slug death")
                slugDeath = True
                game_active = False
            laser.draw(screen)
            laser.animate()
            laser.blinkAnim() #current issue in need of replacement is the laser spawning on the player too 
            laserIMG.laserBlast()
            laserSound.play()
            laserIMG.x = laser.x - 50
            laserIMG.draw(screen)
            
            #laser.x = fireWiz.x
            #laser.draw(screen)
        
        if keys[pygame.K_RIGHT]:
            facing_right = True

            if attack_active != True:
                fireWiz.moveRight()
                fireWiz.animate()
                fireWiz.updateRight()
            else:
                fireWiz.animate()
                fireWiz.fireAttack()
                attack_active = False


        if keys[pygame.K_LEFT]:
            facing_right = False
            if attack_active != True:
                fireWiz.moveLeft()
                fireWiz.animate()
                fireWiz.updateLeft()
            else:
                fireWiz.animate() # Makes attack anim start
                fireWiz.fireAttack()
                attack_active = False #then end

        
        if keys[pygame.K_SPACE]:
            if facing_right == True: #Right side attack
                 attack_active = True
                 fireWiz.animate()   
                 fireWiz.fireAttack()

                 if len(fireballGroup) <= 1:
                     fire1 = Fireball(fireWiz.x,fireWiz.y+15,BLACK)
                     fireballGroup.add(fire1) 
                     fire1.animate()


            else: #Left side attack
                attack_active = True
                fireWiz.animate()
                fireWiz.fireAttack()
            
                if len(leftFireballGroup) <= 1:
                    fire2 = Fireball(fireWiz.x+20,fireWiz.y+30,BLACK)
                    leftFireballGroup.add(fire2)
                    fire2.animate()
     
        
        leftKnight.draw(screen)
        leftKnight.animate()
        leftKnight.updateLeft()
        #leftKnight.glideLeft()

        fireWiz.getBox()
        fireWiz.draw(screen)
        #print(leftFireballGroup)
        
  
       #BRING BACK AFTER ^
        #test = 3 #remoce after ""Left" enemy createsd 
        spawnLeft = 1
        if test == 1 or test == 2:
             enemyGroup.add(Knight)
             test+=1
             #forget what this is for, not moving it
        if spawnLeft == 1:
            leftEnemyGroup.add(leftKnight)


        #IF HIT THRICE NO DRAW, RESET HP WHEN REACHES END ILLUSION SPAWN?

        for e in enemyGroup:
            if e.x <= 1000:
                if testHP > 0:
                    e.draw(screen)
                    e.animate()
                    e.updateRight()
                    e.glideRight()
                else:
                    e.kill()
                    Knight = Enemy(-100,315,BLACK)
                    enemyGroup.add(Knight)
                    testHP = 3
                    enemyDeathTotal += 1 #change back to 1
                    money = options_Font.render(f'Kill Currency: {enemyDeathTotal}', False, (212,175,55))
                    money_rect = money.get_rect(center= (500, 100))

                    #print(enemyDeathTotal)
                    if enemyDeathTotal >= 2: #CHANGE THIS TO 10 LATER
                        Knight.speedChange(0.11)
                    if bossActive == True:
                        Knight.speedChange(0.4)
            if e.x >= 1001:
                e.x = 0
                e.draw(screen)

        for el in leftEnemyGroup:
            if el.x <= 1000:
                if enemyHP > 0:
                    el.draw(screen)
                    el.animate()
                    el.updateLeft()
                    el.glideLeft()
                else:
                    el.kill()
                    leftKnight = leftEnemy(1000,315,BLACK)
                    leftEnemyGroup.add(leftKnight)
                    enemyHP = 3
                    enemyDeathTotal += 1
                    #print(enemyDeathTotal)
                    money = options_Font.render(f'Kill Currency: {enemyDeathTotal}', False, (212,175,55))
                    money_rect = money.get_rect(center= (500, 100))

                    if enemyDeathTotal >= 2: #CHANGE THIS TO !) LATER 2 FOR TESTING FAST #keeping
                        leftKnight.speedChange(0.11)
                    if bossActive == True:
                        leftKnight.speedChange(0.4)
            if el.x <= -100:
                el.x = 1000
                el.draw(screen)  
                
        for f in fireballGroup:
            if len(fireballGroup) == 1:
                f.shoot()
#                fireSound.play()
                f.draw(screen)
                 
                if f.x > (fireWiz.x + 250): #This limits how far away the firball can go to ensure its deleted instead of flaoting
                    f.kill()

                if f.x >= 1010: #of screen killer 
                    f.kill()

            else:
                f.kill()

        for l in leftFireballGroup:
            if len(leftFireballGroup) == 1:
                l.shootLeft()
 #               fireSound.play()
                l.draw(screen)

                if l.x < (fireWiz.x - 250):
                    l.kill()

                if l.x <= 0:
                    l.kill()
            else:
                l.kill()
                
        try:
            if fireWiz.getBox().x - 100 == laserIMG.getBox().x or fireWiz.getBox.x + 100 == laserIMG.getBox().x:
                print("laser death")
                game_active = False
                laser.x = 0
                laserIMG.x = 0
                playerDeath += 1
        except:
            pass

    #    if fireWiz.getBox().x == slug.getBox().x:
    #        print("HIT MAN HIT")

         #Enemy Collisions with projectiles
        try:
            if fire1.getBox().x == Knight.getBox().x:
               fire1.kill()
               fire1.x = fireWiz.x
            #   print("hit")
               testHP -= damage
             #  print(testHP)
               if testHP <= 0:
                   pass
             #      print("got here")
            
            if fire2.getBox().x == Knight.getBox().x:
                fire2.kill()
                fire2.x = fireWiz.x
        #        print("hit 2")
                testHP -= damage
             #   print(testHP)
                if testHP <= 0:
                    pass
           #         print("left death")
        except:
            pass

        #Left side enemy Collisions with projectiles
        try: 
            if fire1.getBox().x == leftKnight.getBoxLeft().x:
                fire1.kill()
                fire1.x = fireWiz.x
          #      print("left enemy hit")
                enemyHP -= damage
               # print(enemyHP)
                if enemyHP <= 0:
                    pass
         #           print("death for that one")

            elif fire2.getBox().x == leftKnight.getBoxLeft().x: #typically not possible but with jump it may be
                fire2.kill()
                fire2.x = fireWiz.x
             #   print("other side if happen")
                enemyHP -= damage
              #  print(enemyHP)
                if enemyHP <= 0:
                    pass
            #        print("detah should happen")
        except:
            pass


        #Enemy with player
        if fireWiz.getBox().x == Knight.getBox().x or fireWiz.getBox().x == leftKnight.getBoxLeft().x:
            print("You die")
            Knight.x = -100
            game_active = False
            leftKnight.x = 1000
            playerDeath += 1

        if fireWiz.getBox().x >= 890 or fireWiz.getBox().x <= -90:
            if fireWiz.getBox().x == -90:
                fireWiz.x = -30
            elif fireWiz.getBox().x == 890:
                fireWiz.x = 890 

    clock.tick(1000)
    pygame.display.update()

