from turtle import Turtle,Screen

starting_point=[(0,0),(0,-20),(0,-40)]
move_distance=20
UP=90
DOWN=270
LEFT=180
RIGHT=0
class Snake:
    def __init__(self):
        self.segments=[]
        self.create_snake()
        self.head=self.segments[0]
        self.tail=self.segments[-1]

    def create_snake(self):
        for number in starting_point:
            self.add_segment(number)
    def add_segment(self,number):
        new_turtle = Turtle(shape="square")
        new_turtle.penup()
        new_turtle.color("white")
        new_turtle.goto(number)
        self.segments.append(new_turtle)

    def extend_segment(self,):
        self.add_segment(self.segments[-1].position())

    def move(self):
        for nos in range(len(self.segments)-1, 0, -1):
            new_x = self.segments[nos - 1].xcor()
            new_y = self.segments[nos - 1].ycor()
            self.segments[nos].goto(new_x, new_y)
        self.head.forward(move_distance)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

    def delete_segment(self):
        for sig in self.segments:
            sig.goto(1000,1000)
        self.segments.clear()
        self.create_snake()
        self.head=self.segments[0]