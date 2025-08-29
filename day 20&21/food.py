import random
from turtle import Turtle



class Fool(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("blue")
        self.penup()
        self.shapesize(0.5,0.5)
        self.refresh()
    def refresh(self):
        position = (random.randint(0, 280), random.randint(0, 280))
        self.goto(position)