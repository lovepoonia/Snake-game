import turtle
import time
import random

delay = 0.1
sc=0
hs=0
bodies=[]

#create a screen
s=turtle.Screen()
s.title("Snake Eat Game")
s.bgcolor("black")
s.setup(width=600,height=600)


#create a snake head
head=turtle.Turtle()
head.speed(0)
head.shape("circle")
head.color("white")
head.penup()
head.goto(0,0)
head.direction="stop"

#create a food
food=turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.fillcolor("blue")
food.penup()
food.ht()
food.goto(150,200)
food.st()

#score
sb=turtle.Turtle()
sb.penup()
sb.color("white")
sb.ht()
sb.goto(-260,260)
sb.write("Score: 0 | High Score: 0")

#create functions
def moveup():
    if head.direction!="down":
        head.direction="up"

def movedown():
    if head.direction!="up":
        head.direction="down"
        
def moveleft():
    if head.direction!="right":
        head.direction="left"
        
def moveright():
    if head.direction!="left":
        head.direction="right"
        
def moveStop():
    head.direction="stop"
    
def move():
    if head.direction=="up":
        y=head.ycor()
        head.sety(y+20)
        
    if head.direction=="down":
        y=head.ycor()
        head.sety(y-20)
        
    if head.direction=="left":
        x=head.xcor()
        head.setx(x-20)
        
    if head.direction=="right":
        x=head.xcor()
        head.setx(x+20)
        
#event listeners
s.listen()
s.onkey(moveup,"Up")
s.onkey(movedown,"Down")
s.onkey(moveleft,"Left")
s.onkey(moveright,"Right")
s.onkey(moveStop,"space")

#main game loop
while True:
    s.update()
    #check for collision with border
    if head.xcor()>290:
        head.setx(-290)
    if head.xcor()<-290:
        head.setx(290)
    if head.ycor()>290:
        head.sety(-290)
    if head.ycor()<-290:
        head.sety(290)
        
    #check for collision with food
    if head.distance(food)<20:
        #move food to random position
        x=random.randint(-290,290)
        y=random.randint(-290,290)
        food.goto(x,y)
        
        #add body to the snake
        body=turtle.Turtle()
        body.speed(0)
        body.shape("square")
        body.color("grey")
        body.penup()
        bodies.append(body)
        
        #shorten the delay
        delay-=0.001
        
        #increase the score
        sc+=1
        if sc>hs:
            hs=sc
        sb.clear()
        sb.write("Score: {} | High Score: {}".format(sc,hs))
        
    #move the body in reverse order
    for i in range(len(bodies)-1,0,-1):
        x=bodies[i-1].xcor()
        y=bodies[i-1].ycor()
        bodies[i].goto(x,y)
        
    if len(bodies)>0:
        x=head.xcor()
        y=head.ycor()
        bodies[0].goto(x,y)
    move()
        
    #check for collision with body
    for body in bodies:
        if body.distance(head)<20:
            head.goto(0,0)
            head.direction="stop"
            time.sleep(1)
            #hide the body segments
            for segment in bodies:
                segment.ht()
            bodies.clear()
            #reset the score
            sc=0
            delay=0.1
            sb.clear()
            sb.write("Score: {} | High Score: {}".format(sc,hs))
    time.sleep(delay)
    
s.mainloop()    