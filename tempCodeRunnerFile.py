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