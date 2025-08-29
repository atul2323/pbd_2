from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time
screen=Screen()
ball=Ball()
scores=Scoreboard()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("pong")
screen.tracer(0)
l_paddle = Paddle(-370)
r_paddle = Paddle(370)

screen.listen()
screen.onkey(r_paddle.paddle_up, "Up")
screen.onkey(r_paddle.paddle_down, "Down")
screen.onkey(l_paddle.paddle_up, "w")
screen.onkey(l_paddle.paddle_down, "s")

game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    if ball.ycor() > 280 or ball.ycor() < -280 :
        ball.bounce_y()
    elif ball.distance(r_paddle)<50 and ball.xcor()>320 or ball.distance(l_paddle)< 50 and ball.xcor()<-320:
        ball.bounce_x()

    if ball.xcor()>330:
        ball.recentre()
        scores.l_point()

    elif ball.xcor()<-330:
        ball.recentre()
        scores.r_point()
screen.exitonclick()