import turtle

from babel.util import missing

screen = turtle.Screen()
screen.title("US States Game Start")
image="blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)




missing_states=[]
guess_states=[]
import pandas
data = pandas.read_csv("50_states.csv")
#print(data)
while len(guess_states)<50:
    answer=screen.textinput(title=f"guess state {len(guess_states)}/50", prompt="guess another state name?").title()
    all_states=data.state.to_list()
    if answer in all_states:
        guess_states.append(answer)
        t=turtle.Turtle()
        t.hideturtle()
        t.penup()
        t.color("black")
        state_data=data[data.state==answer]
        t.goto(state_data.x.item(),state_data.y.item())
        t.write(answer)
    if answer.lower() == "exit":
        for state in all_states:
            if state not in guess_states:
                missing_states.append(state)
        print(missing_states)
        new_data=pandas.DataFrame(missing_states)
        new_data.to_csv("missing_states.csv")
        break




screen.exitonclick()