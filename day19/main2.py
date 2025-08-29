from turtle import Turtle,Screen
screen = Screen()
tim = Turtle()
#screen.exitonclick()


def move_forward():
    tim.forward(100)
def move_backward():
    tim.backward(100)
def move_left():
    new_heading = tim.heading() + 10
    tim.setheading(new_heading)
    tim.forward(100)
def move_right():
    new_heading = tim.heading() - 10
    tim.setheading(new_heading)
    tim.forward(100)
def clear_screen():
    tim.clear()
    tim.home()
screen.listen()
screen.onkey(move_forward,"w")
screen.onkey(move_backward,"s")
screen.onkey(move_left,"a")
screen.onkey(move_right,"d")
screen.onkey(clear_screen,"x")
screen.mainloop()
