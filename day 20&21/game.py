from turtle import Turtle, Screen

import snake
import food
from snake import Snake
from scorcard import Scorcard
scores=Scorcard()
snake = Snake()
import time
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")
food = food.Fool()
game_on = True
while game_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    if snake.head.distance(food) < 15:
        food.refresh()
        scores.increase_score()
        snake.extend_segment()

    if snake.head.xcor() < -280 or snake.head.xcor()>280 or snake.head.ycor()<-280 or snake.head.ycor()>280 :
        scores.reset_score()
        snake.delete_segment()

    for segement in snake.segments[1:]:
        if snake.head.distance(segement) < 10:
            scores.reset_score()
            snake.delete_segment()


screen.exitonclick()
