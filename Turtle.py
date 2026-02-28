import time
from random import randint
import turtle
turtle.bgcolor((0, 0, 0))
values = [0]
turtle.speed(10)
turtle.colormode(255)
def fnct(n, colour):
    startNumber = n
    turtle.pencolor((colour[n][0], colour[n][1], colour[n][2]))
    terminate = False
    length = 0
    turtle.penup()
    turtle.goto(-800, -400)
    turtle.pendown()
    while not terminate:
        if n == 2:
            print((length, n, startNumber))
            turtle.goto((5 * length) - 800, (n/5) - 400)
            terminate = True
        elif n%2 == 1:
            print((length, n, startNumber))
            turtle.goto((5 * length) - 800, (n/5) - 400)
            n=(3*n)+1
        else:
            print((length, n, startNumber))
            turtle.goto((5 * length) - 800, (n/5) - 400)
            n=n/2
        length += 1



    values.append(length)
    print("This took", length, "repeats")

def threenplusonerandom(repeats, maximum):
    repeats_total = repeats
    for i in range(repeats):
        fnct(randint(1, maximum))
    print(values)
    print("The average number of repeats was ", sum(values)/repeats_total)

def threenplusone(final_number):
    colours = [[randint(1, 255), randint(1, 255), randint(1, 255)] for i in range(final_number)]
    for i in range(1, final_number):
        fnct(i, colours)
    print(values)
    print("The average number of repeats was ", sum(values)/final_number)

threenplusone(1000)
