from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("white")
        self.goto(-100,200)
        self.l_score = 0
        self.r_score = 0

    def update_score(self):
        self.goto(-100, 200)
        self.write(self.l_score,align="left",font=("Arial",80,"normal"))
        self.goto(100,200)
        self.write(self.r_score, align="left", font=("Arial",80, "normal"))

    def l_point(self):
        self.clear()
        self.l_score+=1
        self.update_score()

    def r_point(self):
        self.clear()
        self.r_score+=1
        self.update_score()