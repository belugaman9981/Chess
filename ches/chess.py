import turtle

# Screen setup
screen = turtle.Screen()
screen.title("Turtle Chess Board")
screen.bgcolor("white")

# Turtle setup
board = turtle.Turtle()
board.speed(0)
board.penup()
board.hideturtle()

square_size = 60

# Hermès-like light blue
blue = "#7EC8E3"

# Move to starting corner
board.goto(-240, 240)

for row in range(8):
    for col in range(8):
        
        # Choose color
        if (row + col) % 2 == 0:
            color = "white"
        else:
            color = blue
        
        board.fillcolor(color)
        
        board.begin_fill()
        board.pendown()
        
        for _ in range(4):
            board.forward(square_size)
            board.right(90)
        
        board.end_fill()
        board.penup()
        
        board.forward(square_size)

    board.goto(-240, 240 - (row + 1) * square_size)

turtle.done()