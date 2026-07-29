########################################################
########################################################
#
#Your name: Ty Jackosn
#
#Names of people you consulted
#for this assignment(if None, say None): None
#
#I affirm that I have not violated the
#Academic Integrity policies detailed in the syllabus
#
########################################################
########################################################

#Problem 1
'''
Finds the area of a circle based of the radius entred.
'''
def areaOfCircle(r):
    import math
    area = math.pi*(r**2)
    return area
    

########################################################
#Problem 2
def draw_square(t, center_x, center_y, size):
   '''
Draws a square based off the size and center coords.
'''
   import turtle
   start_x = center_x - (size/2)
   start_y = center_y - (size/2)
   t.up()
   t.setposition(start_x, start_y)
   t.down()

   for sides in range(4):
        t.forward(size)
        t.left(90)
########################################################
#Problem 3
def draw_nested_squares(t, center_x, center_y, size, number):
    '''
Draws squares inside other squares increasing size by 20.
'''
   for i in range(number):
       draw_square(t, center_x, center_y, size)
       size = size + 20
#########################################################
#Problem 4
def draw_twisted_squares(t, center_x, center_y, size, number):
    '''
Draws a nice picture of squares that almost looks like a flower.
'''
    angle= 0
    for i in range(number):
        draw_square(t, center_x, center_y, size)
        t.setheading(angle)
        angle += 30
##########################################################
#Problem 5
def square_root(number, num_guesses):
    '''
Gets an approximation of square root.
'''
    guess = number/2
    for i in range(num_guesses):
        guess = .5 * (guess + (number / guess))
    return guess


#Main
def main():
    import math
    r = int(input('Please enter radius: '))
    area = areaOfCircle(r)
    print("Area = " + str(area))
    print()
    
    import turtle
    t = turtle.Turtle()
    draw_square(t, 50, 50, 100)
    
    draw_nested_squares(t, 0, 0, 20, 6)
    
    draw_twisted_squares(t, -50, -50, 60, 18)
    
    guess = square_root(3, 5)
    print("Approximate: ", guess)
    exact = math.sqrt(3)
    print("Actual: ", exact)
    
       
main()
