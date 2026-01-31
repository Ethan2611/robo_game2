


import pgzrun #import pygame
import random #importing random
TITLE="Robo Game" #creating a title
WIDTH=500 #setting the wdith of the screen
HEIGHT=500 #setting the height of the screen
bg=Actor("grass.png",(250,250))
robo=Actor("robo.png",(350,350))
coin=Actor("coin.png",(450,450))
bomb=Actor("bomb.png",(150,150))

def start():
    robo.pos=(350,350)

    move_bomb()


    move_coin()

def move_bomb():
    while True:
        bomb.x=random.randint(20,450)
        bomb.y=random.randint(20,450)
        if  not (bomb.colliderect(robo) or bomb.colliderect(coin)):
            break


def move_coin():
    while True:
        coin.x=random.randint(20,450)
        coin.y=random.randint(20,450)
        if  not (coin.colliderect(robo) or coin.colliderect(bomb)):
            break


def draw():
    bg.draw()
    robo.draw()
    coin.draw()
    bomb.draw()

def update():
    if keyboard.left:
        robo.image="robo_left.png"
        robo.x=robo.x-5
    elif keyboard.right:
        robo.image="robo_right.png"
        robo.x=robo.x+5
    elif keyboard.up:
        robo.image="robo.png"
        robo.y=robo.y-5
    elif keyboard.down:
        robo.image="robo.png"
        robo.y=robo.y+5
    if robo.colliderect(coin):
        move_coin()
    if robo.colliderect(bomb):
        move_bomb()



def on_key_up(key):
    if key in [keys.LEFT,keys.RIGHT]:
        robo.image="robo.png"





start()











pgzrun.go()