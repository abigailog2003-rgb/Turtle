import turtle
turtle.Screen().bgcolor("green")
turtle.title("star pattern")
t = turtle.Turtle()

for i in range(3):
  t.forward(100)
  t.left(120)
i = i +1
 

t.penup()
t.right(90)

t.backward(50)
t.right(90)
t.pendown()



for j in range (3):
  t.backward(100)
  t.right(120)
  j = j+1



turtle.done()  
