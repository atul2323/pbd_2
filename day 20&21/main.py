import time
from turtle import Turtle,Screen
screen = Screen()
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.title("Snake game")
y_cor=[(0,0),(0,-20),(0,-40)]
turtles=[]
for number in range(0,3):
    new_turtle=Turtle(shape="square")
    new_turtle.penup()
    new_turtle.color("white")
    new_turtle.goto(y_cor[number])
    turtles.append(new_turtle)

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    for nos in range(2,0,-1):
        new_x=turtles[nos-1].xcor()
        new_y=turtles[nos-1].ycor()
        turtles[nos].goto(new_x,new_y)
    turtles[0].forward(10)
    turtles[0].left(90)



screen.exitonclick()

