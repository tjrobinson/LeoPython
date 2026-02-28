import numpy as np
import time as t
from random import randint as rnd
def Array(x, y):
    arr = np.array([0 for i in range(0, x*y)])
    arr = arr.reshape((x, y), order='C')
    return arr
currentScreen = Array(5, 30)
def reset_screen():
    global currentScreen
    currentScreen = Array(5, 30)
def cactus():
    global currentScreen
    currentScreen[4, 29] = 1
    currentScreen[3, 29] = 1
def dino(y):
    global currentScreen
    currentScreen[y-1, 5] = 1
def game_loop():
    global currentScreen
    loss = False
    reset_screen()
    dino(5)
    while loss != True:
        print(currentScreen)
        cactus()
        loss = True
game_loop()
