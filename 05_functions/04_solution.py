import math

def circle_status(radius):
    area =  math.pi * radius ** 2 
    circumfurance = 2 * math.pi * radius
    return area , circumfurance

a, c = circle_status(3)
print ("Area : ",round(a,3) , "Circumfurance : ",round(c,2))