from asyncore import write
from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level=0
        self.color("black")
        self.hideturtle()
        self.penup()
        self.goto(-250,250)
        self.write(f"level-{self.level}", align="left", font=FONT)

    def increase_level(self):
        self.clear()
        self.level+=1
        self.write(f"level-{self.level}", align="left", font=FONT)
    def game_over(self):
        self.goto(-10,0)
        self.write("GAME OVER", align="left", font=FONT)