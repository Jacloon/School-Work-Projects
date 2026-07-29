########################################################
########################################################
#
#Your name: Ty Jackson
#
#Names of people you consulted
#for this assignment(if None, say None):None
#
#I affirm that I have not violated the
#Academic Integrity policies detailed in the syllabus
#
########################################################
########################################################
#Problem 1
def for_power(num1, num2):
    '''
    Function:
    This function will raise the first intiger to the power of the second integer.
    
    Parameters:
    num1: A number
    num2: A number
    
    Returns:
    The total of num1 raised to num2.
    '''
    total = 1
    for i in range(1, num2 + 1):
        total = total * num1
    
    return total 
    
    
#########################################################
#While problem 1 
def while_power(num1, num2):
    '''
    Function:
    This function raises the first number to the power of the second using while.
    
    Parameters:
    num1:A number
    num2:A number
    
    Returns:
    The total of num1 raised to num2
    '''
    total = 1
    count = 1
    while count <= num2:
        total = total * num1
        count += 1
        
    return total
#########################################################
#Problem 2
def for_sum_to(n):
    '''
    Function:
    Accepts an intiger and finds the sum of the first n recipricals.
    
    Parameters:
    n: A number
    
    Returns:
    The sum of the first n recipricals.
    '''
    total = 0
    count = 1
    for num in range(n):
        total = total + (1/count)
        count += 1
        
    return total
#########################################################
#While problem 2
def while_sum_to(n):
    '''
    Function:
    Accepts an intiger and finds the sum of the first n recipricals.
    
    Parameters:
    n: A number
    
    Returns:
    The sum of the first n recipricals.
    '''
    total = 0
    count = 1
    while count <= n:
        total = total + (1/count)
        count += 1
        
    return total
##########################################################
#Problem 3
def for_repeat(text, n):
    '''
    Function:
    Creates a string that repreates for given accourance of n.
    
    Parameter:
    text:A string
    n:A number
    
    Return:
    A single string that repeates for the accourance of n.
    '''
    final = ''
    for i in range(n):
        final += text
    return final
###########################################################
#While Problem 3
def while_repeat(text, n):
    '''
    Function:
    Creates a string that repreates for given accourance of n.
    
    Parameter:
    text:A string
    n:A number
    
    Return:
    A single string that repeates for the accourance of n.
    '''
    i = 0
    final = ''
    while i < n:
        final += text
        i += 1
    return final
