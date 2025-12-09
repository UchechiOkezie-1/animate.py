from turtle import *
from colorsys import *
import turtle

speed(0)                  # fastest speed
bgcolor("black")          # black background
h = 0.0                   # start color

for i in range(300):      # I changed 75 → 300 for a fuller spiral
    color(hsv_to_rgb(h, 1, 1))   # rainbow color
    h += 0.005                   # slowly change color (smaller = smoother)
    
    forward(i * 0.1)             # go forward (grows bigger)
    left(59)                     # magic angle for cool spiral
    
    # This inner loop was broken in your code
    for j in range(2):
        left(90)
        circle(100, 90)          # draws nice curves

hideturtle()
done()
