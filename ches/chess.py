import turtle

# -----------------------
# Board setup
# -----------------------

screen = turtle.Screen()
screen.title("Turtle Chess")
screen.setup(700,700)

board_turtle = turtle.Turtle()
board_turtle.speed(0)
board_turtle.penup()
board_turtle.hideturtle()

square_size = 70
start_x = -280
start_y = 280

blue = "#7EC8E3"

# -----------------------
# Draw chessboard
# -----------------------

for row in range(8):
    for col in range(8):

        x = start_x + col * square_size
        y = start_y - row * square_size

        board_turtle.goto(x,y)

        if (row+col) % 2 == 0:
            color = "white"
        else:
            color = blue

        board_turtle.fillcolor(color)

        board_turtle.begin_fill()
        board_turtle.pendown()

        for _ in range(4):
            board_turtle.forward(square_size)
            board_turtle.right(90)

        board_turtle.end_fill()
        board_turtle.penup()

# -----------------------
# Piece system
# -----------------------

pieces = {}

symbols = {
"wK":"♔","wQ":"♕","wR":"♖","wB":"♗","wN":"♘","wP":"♙",
"bK":"♚","bQ":"♛","bR":"♜","bB":"♝","bN":"♞","bP":"♟"
}

def square_center(col,row):
    x = start_x + col*square_size + square_size/2
    y = start_y - row*square_size - square_size/2
    return x,y

def create_piece(piece,col,row):

    t = turtle.Turtle()
    t.penup()
    t.hideturtle()

    x,y = square_center(col,row)
    t.goto(x,y-15)

    t.write(symbols[piece],align="center",font=("Arial",34,"normal"))

    pieces[(col,row)] = piece

# -----------------------
# Starting position
# -----------------------

white_back = ["wR","wN","wB","wQ","wK","wB","wN","wR"]
black_back = ["bR","bN","bB","bQ","bK","bB","bN","bR"]

for i in range(8):
    create_piece(white_back[i],i,7)
    create_piece("wP",i,6)
    create_piece("bP",i,1)
    create_piece(black_back[i],i,0)

# -----------------------
# Click movement
# -----------------------

selected = None

def get_square(x,y):

    col = int((x-start_x)//square_size)
    row = int((start_y-y)//square_size)

    if 0<=col<8 and 0<=row<8:
        return col,row
    return None

def redraw():

    board_turtle.clear()

    # redraw board
    for row in range(8):
        for col in range(8):

            x = start_x + col * square_size
            y = start_y - row * square_size

            board_turtle.goto(x,y)

            if (row+col)%2==0:
                color="white"
            else:
                color=blue

            board_turtle.fillcolor(color)

            board_turtle.begin_fill()
            board_turtle.pendown()

            for _ in range(4):
                board_turtle.forward(square_size)
                board_turtle.right(90)

            board_turtle.end_fill()
            board_turtle.penup()

    # redraw pieces
    drawer = turtle.Turtle()
    drawer.hideturtle()
    drawer.penup()

    for (col,row),piece in pieces.items():

        x,y = square_center(col,row)
        drawer.goto(x,y-15)

        drawer.write(symbols[piece],align="center",font=("Arial",34,"normal"))

def click(x,y):

    global selected

    sq = get_square(x,y)
    if not sq:
        return

    if selected is None:

        if sq in pieces:
            selected = sq

    else:

        piece = pieces[selected]

        if sq in pieces:
            del pieces[sq]

        del pieces[selected]
        pieces[sq] = piece

        selected = None
        redraw()

screen.onclick(click)

redraw()

turtle.done()