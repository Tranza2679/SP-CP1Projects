#Santiago Pineda
import turtle 
import random

num = 0 
cell = 30
 
def setupScreen():
    screen = turtle.Screen()
    screen.title("Maze generator")
    screen.setup(width=2000,height = 1350)
    t = turtle.Turtle()
    return screen, t

def carve_path(grid_row, grid_column, turtle):
    move_row = 0
    move_column = 0
    turtle.penup()
    turtle.goto(-400, 400)
    while True: 
        if move_column != grid_column:
            move_column += 1
            turtle.right(90)
            turtle.forward(100)
            turtle.right(270)
        elif move_column == grid_column and move_row != grid_row:
            move_row += 1
            move_column = 0
            turtle.goto(((move_row * 100) - 400), 400 )
        else:
            break

def create_maze():
    grid = []
    for i in range(0,8):
        column_list = []
        for num in range(0,8):
            column_list.append(random.randint(0,1))
        grid.append(column_list)

screen, t = setupScreen()
carve_path(8,8, t)
turtle.exitonclick()
