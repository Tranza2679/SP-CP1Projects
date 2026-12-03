#Santiago Pineda
import turtle
import random


num = 0
cell = 30
num_two = 0
 
def setupScreen():
    screen = turtle.Screen()
    screen.title("Maze generator")
    screen.setup(width=1500,height = 1000)
    t = turtle.Turtle()
    checker_turtle = turtle.Turtle()
    return screen, t, checker_turtle




def create_maze():
    grid = []
    i = 0
    num = 0
    num_two = 0
    for num in range(0,8):
        column_list = []
        num_two = 0
        for num_two in range(0,4):
            random_num = random.randint(0,20)
            if random_num <= 10:
                column_list.append(0)
            else:
                column_list.append(1)
            num_two += 1
            grid.append(column_list)
            num += 1
        i += 1
    return grid


def create_square(turtle, grid_point, grid_row_point):
    i = 0
    for i in range(4):
        if grid_point[grid_row_point][i] == 1:
            turtle.pendown()
            turtle.left(90)
            turtle.forward(25)
            i += 1
        elif grid_point[grid_row_point][i] == 0:
            turtle.penup()
            turtle.left(90)
            turtle.forward(25)
            i += 1


def checker(grid_row, grid_column, turtle):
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


def draw_maze(grid,turtle, grid_row, grid_column):
    screen.tracer(0)
    move_row = 0
    move_column = 0
    turtle.penup()
    turtle.goto(-400,400)
    turtle.pendown()
    turtle.left(270)
    i = 0 
    for i in range(4):
        turtle.forward(800)
        turtle.left(90)
        i += 1
    turtle.penup()
    turtle.goto(-350,400)
    turtle.left(90)
    num = 0
    while True:
        if move_column != grid_column:
            move_column += 1
            turtle.right(90)
            turtle.forward(100)
            turtle.right(270)
            create_square(t, grid, num)
            num += 1
        elif move_column == grid_column and move_row != grid_row:
            turtle.penup()
            move_row += 1
            move_column = 0
            num = 0
            turtle.goto(((move_row * 100) - 400), 400 )
            turtle.pendown()
        else:
            break

    screen.update()
    print(grid)

   


screen, t, checker_turtle = setupScreen()
"""carve_path(8,8, t)"""
grid = create_maze()
draw_maze(grid, t, 8, 8)
turtle.exitonclick()

