import time
from random import randint
import turtle
turtle.colormode(255)
turtle.bgcolor((0, 0, 0))
originx = 0
originy = 0
def fourQuadrants():
    global originx
    global originy
    turtle.resetscreen()
    turtle.speed(10)
    turtle.screensize(1500, 1500)
    turtle.pencolor((255, 255, 255))
    turtle.goto(0, 1000)
    turtle.goto(0, -1000)
    turtle.goto(0, 0)
    turtle.goto(1000, 0)
    turtle.goto(-1000, 0)
    originx = 0
    originy = 0
def topRightQuadrant():
    global originx
    global originy
    turtle.resetscreen()
    turtle.speed(10)
    turtle.screensize(1500, 1500)
    turtle.pencolor((255, 255, 255))
    originx = -300
    originy = -300
    turtle.penup()
    turtle.goto(-300, 0)
    turtle.pendown()
    turtle.goto(-300, 750)
    turtle.goto(-300, -750)
    turtle.goto(-300, -300)
    turtle.goto(750, -300)
    turtle.goto(-750, -300)

values = [0]
def fnct(n, colour, height):
    global originx
    global originy
    startNumber = n
    turtle.pencolor((colour[n][0], colour[n][1], colour[n][2]))
    terminate = False
    length = 0
    turtle.penup()
    turtle.goto(originx, originy)
    turtle.pendown()
    while not terminate:
        if n == 2:
            print((length, n, startNumber))
            turtle.goto((length * 5) + originx, (n / height) + originy)
            terminate = True
        elif n%2 == 1:
            print((length, n, startNumber))
            turtle.goto((length * 5) + originx, (n / height) + originy)
            n=(3*n)+1
        else:
            print((length, n, startNumber))
            turtle.goto((length * 5) + originx, (n / height) + originy)
            n=n/2
        length += 1
    turtle.update()
   



    values.append(length)
    print("This took", length, "repeats")

def threenplusonerandom(repeats, maximum):
    repeats_total = repeats
    for i in range(repeats):
        fnct(randint(1, maximum))
    print(values)
    print("The average number of repeats was ", sum(values)/repeats_total)

def threenplusone(final_number, height):
    topRightQuadrant()
    screen = turtle.Screen()
    screen.tracer(0, False)
    colours = [[randint(1, 255), randint(1, 255), randint(1, 255)] for i in range(final_number)]
    for i in range(1, final_number):
        fnct(i, colours, height)
    print(values)
    print("The average number of repeats was ", sum(values)/final_number)
    screen.update()

def qdrtc(a, b, c, start, end):
    screen = turtle.Screen()
    screen.tracer(False)
    fourQuadrants()
    turtle.penup()
    turtle.goto(start*5, ((a * (start**2)) + (start * b) + c))
    turtle.pendown()
    for x in range(start, end):
        turtle.goto(x*5, ((a * (x**2)) + (x * b) + c))
    screen.update()

threenplusone(10000, 10000)
