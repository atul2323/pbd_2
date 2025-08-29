from turtle import Turtle, Screen

class Scorcard(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        self.penup()
        self.color("white")
        self.goto(0, 270)
        self.hideturtle()
        with open("data.txt", "r") as data:
            self.highscore=int(data.read())


    def update_score(self):
        self.clear()
        self.write(f"score {self.score} high score-{self.highscore}", align="center", font=("Arial", 24, "normal"))

    def reset_score(self):
        if self.score>self.highscore:
            self.highscore=self.score
            with open("data.txt","w") as data:
                data.write(f"{self.highscore} ")
        self.score=0
        self.update_score()

    def increase_score(self):
        self.score+=1
        self.update_score()
