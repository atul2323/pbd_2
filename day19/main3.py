import random
from turtle import Turtle,Screen
screen = Screen()
new_turtle = Turtle()
colors=["red","pink","blue","black","green","purple"]
screen.setup(500,400)
user_bet=str(screen.textinput(title="Make your bet",prompt="Which color will win?"))
y_cor=[0,30,60,90,-30,-60,]
is_race_on=False
all_turtles=[]
if user_bet:
    is_race_on=True
for number in range(0,6):
    new_turtle=Turtle(shape="turtle")
    new_turtle.penup()
    new_turtle.color(colors[number])
    new_turtle.goto(x=-240, y=y_cor[number])
    all_turtles.append(new_turtle)

while is_race_on:

    for turtle in all_turtles:
        distance=random.randint(0,10)
        turtle.forward(distance)
        if turtle.xcor()>240:
            winning_turtle=turtle.pencolor()
            if winning_turtle==user_bet:
                print("You Win!")
                is_race_on=False
            else:
                print(f"You Lose! {winning_turtle} won")
                is_race_on=False


screen.exitonclick()