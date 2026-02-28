import turtle as t
screen = t.Screen()
screen.tracer(False)
t.screensize(1000, 1000)
t.colormode(255)
t.bgcolor((0, 0, 0))
t.pencolor((255, 255, 255))
gameGrid = []
playerTurn = 0
def resetScreen(grid):
    t.penup()
    t.goto(-500, -150)
    t.pendown()
    t.goto(500, -150)
    t.penup()
    t.goto(-500, 150)
    t.pendown()
    t.goto(500, 150)
    t.penup()
    t.goto(-150, -500)
    t.pendown()
    t.goto(-150, 500)
    t.penup()
    t.goto(150, -500)
    t.pendown()
    t.goto(150, 500)
    t.penup()
    screen.update()
    grid = [[" " for i in range(3)] for i in range(3)]
    return grid

def winCheck(gameGrid, n_o):
    diagonalOne = [gameGrid[0][0], gameGrid[1][1], gameGrid[2][2]]
    diagonalTwo = [gameGrid[2][0], gameGrid[1][1], gameGrid[0][2]]
    rowOne = [gameGrid[0]]
    rowTwo = [gameGrid[1]]
    rowThree = [gameGrid[2]]
    columnOne = [gameGrid[0][0], gameGrid[1][0], gameGrid[2][0]]
    columnTwo = [gameGrid[0][1], gameGrid[1][1], gameGrid[2][1]]
    columnThree = [gameGrid[0][2], gameGrid[1][2], gameGrid[2][2]]
    checks = [diagonalOne, diagonalTwo, rowOne, rowTwo, rowThree, columnOne, columnTwo, columnThree]
    for x in checks:
        counts = 0
        for y in x:
            if y == n_o:
                counts += 1
        if counts == 3:
            if n_o == 0:
                print("X has won!")
            else:
                print("O has won!")
   
   
def nought_or_cross(n_o, square):
    global gameGrid
    print(square, n_o)
    valid = False
    shape_centre =[0, 0]
    columns = [["L", -250], ["M", 0], ["R", 250]]
    rows = [["BOT", -250], ["MID", 0], ["TOP", 250]]
    for x in range(len(columns)):
        if square[4] == columns[x][0]:
            column = x
            shape_centre[0] = columns[x][1]
            for y in range(len(rows)):
                if square[0:3] == rows[y][0]:
                    shape_centre[1] = rows[y][1]
                    row = y
                    valid = True
   
    if valid == True and gameGrid[column][row] == " ":
        gameGrid[column][row] = n_o
        diagonalOne = [gameGrid[0][0], gameGrid[1][1], gameGrid[2][2]]
        diagonalOne = [gameGrid[0][2], gameGrid[1][1], gameGrid[2][0]]
        drawShape(shape_centre, n_o)
        if n_o == 0:
            winCheck(gameGrid, n_o)
            return 1
        else:
            winCheck(gameGrid, n_o)
            return 0
    else:
        return n_o

def diagonal(midpoint_of_click, x, y):
    t.goto(midpoint_of_click[0] + x, midpoint_of_click[1] + y)
    t.goto(midpoint_of_click[0], midpoint_of_click[1])

def drawShape(midpoint_of_click, n_o):
    if n_o == 0:
        t.penup()
        t.goto(midpoint_of_click[0], midpoint_of_click[1])
        t.pendown()
        diagonal(midpoint_of_click, 75, 75)
        diagonal(midpoint_of_click, -75, 75)
        diagonal(midpoint_of_click, 75, -75)
        diagonal(midpoint_of_click, -75, -75)
        t.update()
        t.hideturtle()
        print(gameGrid)
    else:
        t.penup()
        t.goto(midpoint_of_click[0], midpoint_of_click[1] - 75)
        t.pendown()
        t.circle(75)
        t.update()
        t.hideturtle()
        print(gameGrid)


def getMousePos(x, y):
    global playerTurn
    global gameGrid
    print(x, y)
    if x < -150 and y < -150:
        playerTurn = nought_or_cross(playerTurn, "BOT_L")
    elif x < -150 and y > -150 and y < 150:
        playerTurn = nought_or_cross(playerTurn, "MID_L")
    elif x < -150 and y > 150:
        playerTurn = nought_or_cross(playerTurn, "TOP_L")
    elif x > -150 and x < 150 and y < -150:
        playerTurn = nought_or_cross(playerTurn, "BOT_M")
    elif x > -150 and x < 150 and y > -150 and y < 150:
        playerTurn = nought_or_cross(playerTurn, "MID_M")
    elif x > -150 and x < 150 and y > -150:
        playerTurn = nought_or_cross(playerTurn, "TOP_M")
    elif x > 150 and y < -150:
        playerTurn = nought_or_cross(playerTurn, "BOT_R")
    elif x > 150 and y > -150 and y < 150:
        playerTurn = nought_or_cross(playerTurn, "MID_R")
    elif x > 150 and y > 150:
        playerTurn = nought_or_cross(playerTurn, "TOP_R")

t.onscreenclick(getMousePos)
gameGrid = resetScreen(gameGrid)
t.mainloop()
