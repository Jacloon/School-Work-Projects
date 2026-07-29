########################################################
########################################################
#
#Your name: Ty Jackson
#
#Names of people you consulted
#for this assignment(if None, say None): None
#
#I affirm that I have not violated the
#Academic Integrity policies detailed in the syllabus
#
########################################################
########################################################
#Setup
def draw_pie_slice(t, center_x, center_y, radius, begin_angle, end_angle, color):
    """
    Function draw_pie_slice draws a slice of a pie
    Parameters:
    t: Reference to a turtle (used for drawing)
    center_x: x coordinate of center of pie
    center_y: y coordinate of center of pie
    radius: radius of pie
    begin_angle: angle where pie piece starts - 0 means on the x axis
    end_angle: angle where pie piece ends
    color: color used to fill the piece
    Returns:
    Nothing
    """
    import math
    begin_x = radius*math.cos(begin_angle*math.pi/180) + center_x
    begin_y = radius*math.sin(begin_angle*math.pi/180) + center_y
    arc_angle = end_angle - begin_angle
    t.up()
    t.goto(center_x, center_y)
    t.down()
    t.fillcolor(color) #set the color used for filling
    t.begin_fill() #mark the beginning of the polygon to be filled
    t.goto(begin_x, begin_y)
    t.setheading(90+begin_angle)
    t.circle(radius, arc_angle)
    t.end_fill() #mark the end of the polygon to be filled. This also causes the
    
#######################################################
def draw_pie_chart(t, r, data):
    '''
    Function:
    Draws a pie chart given a list and radius.
    
    Parameters:
    t:turtle
    r:radius
    data:a list of numbers
    
    return:
    Draws a pie chart with diffrent color slices.
    '''
    list_total = 0
    for a in data:
        list_total += a
    color = ['red', 'blue', 'green', 'purple', 'yellow', 'white', 'orange']
    start_angle = 0
    
    for i in range(len(data)):
        slice_angle = (data[i]/list_total) * 360
        draw_pie_slice(t, 0, 0, r, start_angle, start_angle + slice_angle, color[i])
        start_angle += slice_angle
###############################################################
def calc_pi(n):
    '''
    Function:
    Estimates the value of pi given n.
    
    Parameters:
    n:An integer
    
    Returns:
    Returns and approximation of pi.
    '''
    guess = 0.0
    sign = 1
    
    for i in range(1, n+n, 2):
        term = sign * (1/i)
        guess += term
        sign *= -1
        
    pi_guess = 4 * guess
    return pi_guess
        
########################################################
def is_perfect(number):
    '''
    Function:
    Determins if a given number is a pefect number.
    
    Parameters:
    number:An integer.
    
    Returns:
    True or false if it is a perfect number or not.
    '''
    div_sum = 0
    
    for i in range(1, number):
        if number % i == 0:
            div_sum += i
            
    if div_sum == number:
        return True
    else:
        return False
#######################################################
def find_perfect(a, b):
    '''
    Function:
    Prints all perfect numbers in a given range.
    
    Parameters:
    a:An intiger
    b:An intiger
    
    Returns:
    Prints all perfect numbers in a range.
    '''
    for number in range(a, b + 1):
        if is_perfect(number):
            print(number) 
    
########################################################
def main():
    import turtle
    t = turtle.Turtle()
    draw_pie_chart(t, 100, [300,100,200,400,500])
    calc_pi(6)
    is_perfect(28)
    find_perfect(1, 1000)