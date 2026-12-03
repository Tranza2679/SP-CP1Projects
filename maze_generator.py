#Santiago Pineda
import turtle
import random
def setupScreen(): #Creates the screen and turtle, changes the screen's width and height along with the title.
    screen = turtle.Screen()
    screen.title("Maze generator")
    screen.setup(width=1500,height = 1000)
    t = turtle.Turtle()
    return screen, t




def create_maze(rows, columns):
    grid = [] #a empty list for the maze grid to be put i
    for row in range(rows): #Repeats for every row that it is given
        row_list = []
        for column in range(columns): #This loop repeats for how much columns its given
            walls = [] #For all four walls a square has! since we're using squares
            for wall in range(0,4):
                random_num = random.randint(0,1) #Gives a random number and has it appended to the list  
                if random_num == 0:
                    walls.append(0)
                else:
                    walls.append(1)
            row_list.append(walls)
        grid.append(row_list)
    return grid


def create_square(turtle, walls, cell):
    turtle.setheading(0) #Sets the turtle at a fixed degree when this function is called
    for wall in walls: 
        if wall == 1:
            turtle.pendown() 
        else:
            turtle.penup()
        t.forward(cell) #It moves for what the cell it is given is, i.e if its 800 then it would move 800 pixels.
        t.right(90)


def draw_maze(grid,turtle, grid_row, grid_column): #The function that draws the maze as a whole using the create square function!
    #This part of the function sets the turtle in a certain spot to make the whole square of the maze, and uses screen tracer to get results quickly
    screen.tracer(0)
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
    for row in range(grid_row): #This part of the function creates our individual square by repeatig it for its respective ranges and using range and colum to chaange what square is being made.
        for column in range(grid_column):
            turtle.penup()
            x_position = -400 + (column * cell_size)
            y_position = 400 - (row * cell_size)
            turtle.goto(x_position,y_position)
            create_square(t, grid[row][column], cell_size)
    turtle.hideturtle()
    screen.update()

def main():
    print("welcome to maze generator!")
    screen, t = setupScreen()
    grid = create_maze(16, 16)
    draw_maze(grid, t, 16, 16)
    turtle.exitonclick()

main()
