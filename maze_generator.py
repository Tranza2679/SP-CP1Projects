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
    i = 0
    num = 0
    for i in range(0,8):
        column_list = []
        for num in range(0,8):
            random_num = random.randint(1,10)
            if random_num <= 5:
                column_list.append(0)
            else:
                column_list.append(1)
            num += 1
        grid.append(column_list)
        i += 1
        grid[0][]
    return grid

def create_square(turtle):
    turtle.pendown()
    i = 0
    turtle.begin_fill()
    for i in range(4):
        turtle.left(90)
        turtle.forward(25)
        i += 1
    turtle.end_fill()

    

screen, t = setupScreen()
"""carve_path(8,8, t)"""
create_square(t)
grid = create_maze()
print(grid)
turtle.exitonclick()
