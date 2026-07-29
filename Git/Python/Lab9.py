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
#Problem 1
def separate_characters(s):
    '''
    Function:
    Seperates all characters in a string
    
    Parameters:
    s: A string
    
    Returns:
    a list with seperated characters
    '''
    new = []
    for item in s:
        new.append(item)
    
    return new
##########################################################
#Problem 2
def has_duplicates(a_list):
    '''
    Function:
    Tells you if a given list contains duplicates.
    
    Parameters:
    a_list: A list
    
    Returns:
    true or false based off if there are duplicates
    '''
    for i in range(len(a_list)):
        for j in range(i+1, len(a_list)):
            if a_list[i] == a_list[j]:
                return True
            
    return False
##########################################################
#Problem 3
def remove_duplicates(a_list):
    '''
    Functions:
    Removes any duplicate ints
    
    Parameters:
    a_list: A list
    
    Returns:
    A new list with no duplicates
    '''
    new = []
    for item in a_list:
        if item not in new:
            new.append(item)
            
    return new
#########################################################
#Problem 4:
def union(a_list, b_list):
    '''
    Function:
    makes new list that has elments in a list or b list
    
    Parameters:
    a_list: A list
    b_list: A list
    
    Returns:
    A new list with values from a or b list.
    '''
    new = []
    for item in a_list:
        if item not in a_list:
            new.append(item)
    for item in b_list:
        if item not in b_list:
            new.append(item)
    
    return new
############################################################
#Problem 5
def intersect(a_list, b_list):
    '''
    Functions:
    makes a new list of values in a and b list without duplication
    
    Parameters:
    a_list: A list
    b_list: A list
    
    Returns:
    A new list with values in both a and b list without duplication.
    '''
    new = []
    for item in a_list:
        if item not in new:
            new.append(item)
    for item in b_list:
        if item not in new:
            new.append(item)
    
    return new
####################################################
#Problem 6
def difference(a_list, b_list):
    '''
    Functions:
    makes a new list that has everything in a list but not b list without any duplication
    
    Parameters:
    a_list: A list
    b_list: A list
    
    Returns:
    A new list that has everything in a list but not b list without duplication
    '''
    new = []
    for item in a_list:
        if item not in new:
            new.append(item)
    for item in b_list:
        new.append(item)
    
    return new
#######################################################
#Problem 7
def separate_words(s):
    '''
    Function:
    takes a sentence and seperates all words into indvidual strings.
    
    Parameters:
    s: A string
    
    Returns:
    a list that has each word as an indvidual string.
    '''
    new = []
    new_word = ''
    in_word = False
    
    for item in s:
        if item != ' ':
            new_word += item
            in_word = True
        elif in_word:
            new.append(new_word)
            new_word = ''
            in_word = False
    
    if in_word:
        new.append(new_word)
   
            
    return new
            
        
            
####################################################################
#Problem 8:
def join_words(glue_symbol, a_list):
    '''
    Function:
    Joins words together with a symbol
    
    Parameters:
    glue_symbol: The symbol that will connect words
    a_list: a list of words
    
    Returns:
    A new list with the words joined together
    '''
    new = ''
    for item in a_list:
        if item == ' ':
            new += glue_symbol
        else:
            if item != ' ':
                new += item
        
    return new
#######################################################
#Problem 9
def is_anagram(s1, s2):
    
    '''
    Function:
    Determins if two strings are anagrams.
    
    Parameters
    s1: String 1
    s2: String 2
    
    Returns:
    Returns true or false based of if they are anagrams
    '''
    if len(s1) != len(s2):
        return False
    
    s1_count = []
    s2_count = []
    
    for item in s1:
        if item in s1_count:
            s1_count[item] += 1
        else:
            s1_count[item] = 1
            
    for item in s2:
        if item in s2_count:
            s2_count[item] += 1
        else:
            s2_count[item] = 1
            
    for item in s1_count:
        if s1_count[item] != s2_count[item]:
            return False
    
    return True
#################################################
def main():
    separate_characters('hello there')
    has_duplicates([1,4,6,34,6,3])
    remove_duplicates([1,4,6,34,6,3])
    union([1, 3, 5, 6, 4, 6, 3, 10], [3, 15, 34, 6, 7, 90, 4, 20])
    intersect([1, 3, 5, 6, 4, 6, 3, 10], [3, 15, 34, 6, 7, 90, 4, 20])
    difference([1, 3, 5, 6, 4, 6, 3, 10], [3, 15, 34, 6, 7, 90, 4, 20])
    separate_words('this is for a test')
    join_words('+', ['this is for a test'])
    is_anagram('battleship', 'batman')
    
main()
    
    
        
    
    
        
                
        