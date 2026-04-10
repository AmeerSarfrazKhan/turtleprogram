import turtle
import random

ending_point=turtle.Turtle()
screen=turtle.Screen()

screen.setup(600,400)


ending_point.penup()
ending_point.goto(220,100)
ending_point.setheading(270)
ending_point.pendown()
ending_point.forward(220)


colors=["red","blue","green","orange","purple"]

all_turtle=[]

y_position=-100

for color in colors:
      t= turtle.Turtle()
      t.shape("turtle")
      t.color(color)
      t.penup()
      t.goto(x=-90,y=y_position)
      
      y_position=y_position+40
      all_turtle.append(t)


go=True


while(go):
  
  for racer in all_turtle:
    speed=random.randint(0,10)
    racer.forward(speed)
    
    
    if(racer.xcor()>220):
      
      go=False
      winner_color=racer.fillcolor()
      
      racer.write("I won", font=("Arial",16,"bold"))





screen.exitonclick()

   
    
      
      
      
      
      
      
      
    





