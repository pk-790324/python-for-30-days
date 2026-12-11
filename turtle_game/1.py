import turtle
screen=turtle.Screen()
obj=turtle.Turtle()

# making square


# obj.forward(150)
# obj.left(90)
# obj.forward(150)
# obj.left(90)
# obj.forward(150)
# obj.left(90)
# obj.forward(150)
# screen.exitonclick()


# random shape 1

# screen.bgcolor("blue")
# screen.title("T shape")
# obj.pensize(5)
# obj.pencolor("red")
# obj.left(90)
# obj.forward(100)
# obj.left(90)
# obj.forward(50)
# obj.left(180)
# obj.forward(100)
# screen.exitonclick()



# HERD OF TURTLE 

# ram=turtle.Turtle()
# ram.pensize(10)
# ram.pencolor("red")
# ram.forward(150)
# ram.left(120)
# ram.forward(150)
# ram.left(120)
# ram.forward(150)
# ram.right(60)
# ram.forward(200)

# sita=turtle.Turtle()
# sita.pensize(5)
# sita.pencolor('blue')
# sita.forward(100)
# sita.left(90)
# sita.forward(100)
# sita.left(90)
# sita.forward(100)
# sita.left(90)
# sita.forward(100)

# screen.exitonclick()



# =======================================
# ======= FOR LOOP ======================
# =======================================

# screen.bgcolor("lightgreen")
# obj.color("blue")
# obj.shape('turtle')
# obj.up()
# dist=5
# for _ in range(60):
#     obj.stamp()
#     obj.forward(dist)
#     obj.right(24)
#     dist+=2
# screen.exitonclick()


# =======================================
# ======= MIXED UP ======================
# =======================================

screen.bgcolor("lightgreen")
obj.color("blue")
obj.shape("turtle")
obj.penup()

for _ in range(10):
    obj.forward(50)
    obj.stamp()
    obj.forward(-50)
    obj.right(36)
screen.exitonclick()