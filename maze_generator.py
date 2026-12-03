#Santiago Pineda
import turtle
import random


num = 0
num_two = 0
 
def setupScreen():
    screen = turtle.Screen()
    screen.title("Maze generator")
    screen.setup(width=1500,height = 1000)
    t = turtle.Turtle()
    checker_turtle = turtle.Turtle()
    return screen, t, checker_turtle




def create_maze(rows, columns):
    grid = []
    for row in range(rows):
        row_list = []
        for column in range(columns):
            walls = []
            for wall in range(0,4):
                random_num = random.randint(0,20)
                if random_num <= 10:
                    walls.append(0)
                else:
                    walls.append(1)
            row_list.append(walls)
        grid.append(row_list)
    return grid


def create_square(turtle, walls, cell):
    turtle.setheading(0)
    for wall in walls: 
        if wall == 1:
            turtle.pendown() 
        else:
            turtle.penup()
        t.forward(cell)
        t.right(90)


def draw_maze(grid,turtle, grid_row, grid_column):
    screen.tracer(0)
    move_row = 0
    move_column = 0
    turtle.penup()
    turtle.goto(-400,400)
    turtle.pendown()
    turtle.left(270)
    cell_size = 800 // grid_column
    i = 0 
    for i in range(4):
        turtle.forward(800)
        turtle.left(90)
        i += 1
    turtle.penup()
    turtle.goto(-350,400)
    turtle.left(90)
    num = 0
    for row in range(grid_row):
        for column in range(grid_column):
            turtle.penup()
            x_position = -400 + (column * cell_size)
            y_position = 400 - (row * cell_size)
            turtle.goto(x_position,y_position)
            create_square(t, grid[row][column], cell_size)
    turtle.hideturtle()
    screen.update()
    print(grid)

screen, t, checker_turtle = setupScreen()
grid = create_maze(16, 16)
draw_maze(grid, t, 16, 16)
turtle.exitonclick()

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