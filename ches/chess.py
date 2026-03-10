import turtle

screen = turtle.Screen()
screen.title("Turtle Chess")
screen.bgcolor("white")

board = turtle.Turtle()
board.speed(0)
board.penup()
board.hideturtle()

pieces = turtle.Turtle()
pieces.penup()
pieces.hideturtle()

square = 60
blue = "#7EC8E3"

start_x = -240
start_y = 240

# Draw board
for row in range(8):
    for col in range(8):

        x = start_x + col * square
        y = start_y - row * square

        board.goto(x, y)

        if (row + col) % 2 == 0:
            color = "white"
        else:
            color = blue

        board.fillcolor(color)

        board.begin_fill()
        board.pendown()

        for _ in range(4):
            board.forward(square)
            board.right(90)

        board.end_fill()
        board.penup()

# Chess symbols
white = ["♖","♘","♗","♕","♔","♗","♘","♖"]
black = ["♜","♞","♝","♛","♚","♝","♞","♜"]

def place_piece(symbol, col, row):
    x = start_x + col * square + square/2
    y = start_y - row * square - square + square/2
    pieces.goto(x, y-10)
    pieces.write(symbol, align="center", font=("Arial", 28, "normal"))

# Place black pieces
for i in range(8):
    place_piece(black[i], i, 0)
    place_piece("♟", i, 1)

# Place white pieces
for i in range(8):
    place_piece("♙", i, 6)
    place_piece(white[i], i, 7)

turtle.done()