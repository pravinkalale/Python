import turtle

t = turtle.Turtle()
t.speed(3)

t.color("red")
t.fillcolor("red")

t.begin_fill()
t.left(140)
t.forward(180)
t.circle(-90, 200)
t.left(120)
t.circle(-90, 200)
t.forward(180)
t.end_fill()

# White P in heart
t.penup()
t.goto(0, 90)  # P ko heart ke center mein move karega
t.color("white")
t.write("P", align="center", font=("Arial", 60, "bold"))

t.hideturtle()
turtle.done()