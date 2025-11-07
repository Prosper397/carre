from turtle import *
def carre():
    down()
    for a in range(0, 5):
        forward(120)
        left(90)
    up()

def car4():
   up()
   goto(-300, 0)
   for i in range(0, 5):
       up()
       carre()
       up()
       forward(170)

car4()
