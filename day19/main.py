from turtle import Turtle,Screen
screen = Screen()
tim = Turtle()

game=True
while game==True:
    move = str(input("enter your move: "))
    if move=="w":
        tim.left(90)
        tim.forward(100)
    elif move=="s":
        tim.right(90)
        tim.forward(100)
    elif move=="a":
        tim.circle(100)
    elif move=="d":
        tim.right(0)
        tim.forward(100)

    elif move==("x"):
        tim.reset()
        game=False


screen.exitonclick()