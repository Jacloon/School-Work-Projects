########################################################
########################################################
#
#Your name: Ty Jackson
#
#Names of people you consulted
#for this assignment(if None, say None): None

#I affirm that I have not violated the
#Academic Integrity policies detailed in the syllabus
#
########################################################
########################################################
#Problem 1
def two_max(a , b):
    '''
    Function:
    two_max returns the greater of two numbers
    
    Parameters:
    a: The first number.
    b: The second number.
    
    Returns:
    The greater of the two parameters (result).
    '''
    if a > b:
        result = a
    else:
        result = b
    
    return result
##############################################
#Problem 2
def two_min(a, b):
    '''
    Function:
    two_min returns the smaller of two numbers
    
    Parameters:
    a: The first number.
    b: The second number.
    
    Returns:
    The smaller of the two parameters (result).
    '''
    if a < b:
        result = a
    else:
        result = b
        
    return result
################################################
#Problem 3
def three_max_v1(a, b, c):
    '''
    Function:
    three_max_v1 returns the greater of three numbers
    
    Parameters:
    a: The first number.
    b: The second number.
    c: The third number.
    
    Returns:
    The greatest of three parameters (result).
    '''
    if a > b and a > c:
        result = a
    elif b > a and b > c:
        result = b
    elif c > a and c > b:
        result = c
    
    return result
#################################################
#problem 4
def three_max_v2(a, b, c):
    '''
    Function:
    three_max_v2 returns the greater of three numbers without using if statements.
    
    Parameters:
    a: The first number.
    b: The second number.
    c: The third number
    
    Returns:
    The greatest of the three parameters (result).
    '''
    highone = two_max(a , b)
    highest = two_max(highone, c)

    return highest    
    
##################################################
#Problem 5
def is_odd(a):
    '''
    Function:
    is_odd checks if the number provided is odd, if it is it will return true.
    
    Parameters:
    a: The number.
    
    Returns:
    If the number was odd or not.
    '''
    if a%2:
        result = 'True'
    else:
        result = 'False'
    
    return result
##################################################
#Problem 6
def length(s):
    '''
    Function:
    lengths returns the length of a string.
    
    Parameters:
    s: The string.
    
    Returns:
    How many characters are in the string.
    '''
    bucket = 0
    for letter in s:
        bucket += 1
    
    return bucket
###################################################
#Problem 7
def sum_odd(n):
    '''
    Function:
    sum_odd returns the sum of all numbersa between 1 and the number entred.
    
    Parameters:
    n: The number.
    
    Returns:
    The sum of all the odd numbers between 1 and n.
    '''
    bucket = 0
    for num in range(1, n, 2):
        bucket += num
        
    return bucket
###################################################
#Problem 8
def sum_series(m, n):
    '''
    Function:
    sum_series returns the sum of numbers between 1 and m divisible by n
    
    Parameters:
    m: The end number.
    n: The number to divide by.
    
    Returns:
    The sum of all the divisble values.
    '''
    bucket = 0
    for num in range(1, m ):
        if num%n == 0 :
            bucket += num 

    return bucket
#####################################################
#Problem 9
def my_max(aList):
    '''
    Function:
    my_max returns the greatest number in the list.
    
    Parameters:
    alist: A list of numbers.
    
    Returns:
    The greatest number in the list.
    '''
    max = 0
    for num in aList:
        if num > max:
            max = num
    
    return max
######################################################
#Problem 10
def my_min(aList):
    '''
    Function:
    my_min returns the smallest value of a list.
    
    Parameters:
    alist: A list of numbers.
   
    Returns:
    The smallest number in the list. 
    '''
    min = 1000
    for num in aList:
        if num < min:
            min = num
    
    return min
#######################################################

    