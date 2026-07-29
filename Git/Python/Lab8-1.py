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
def reverse_string(s):
    '''
    Function:
    returns the entred string backwards.
    
    Parameters:
    s: A string
    
    Returns:
    Returns the given string.
    '''
    new = ''
    for c in range(len(s)-1,-1,-1):
        new += s[c]
    
    return new
#############################################################
#Problem 2
def remove_character(s, c):
    '''
    Function:
    This function removes a given character from a string.
    
    Parameters:
    s: The given String
    c: The character
    
    Returns:
    Returns the string without the character.
    '''
    new = ''
    for i in range(len(s)):
        if s[i] != c:
            new += s[i]
            
    return new
#############################################################
#Problem 3
def is_palindromes(s):
    '''
    Function:
    This function checks to see if the given string is read the same in reverse
    
    Parameters:
    s: A given string
    
    Returns:
    Returns true or false based of if the string is a palindromes.
    '''
    test1 = s
    test2 = reverse_string(s)
    if test1 == test2:
        return True
    else:
        return False
###########################################################################
#Problem 4
def remove_string(s, s_remove):
    '''
    Functions:
    takes a certin string out of a given string.
    
    Parameters
    s: The string
    s_remove:The string that you want to remove.
    
    Returns:
    The orginal string with the desired part removed.
    '''
    new = s
    for i in range(len(s_remove)):
        index = new.find(s_remove)
        new = new[:index] + new[index + len(s_remove):]
    
    
    return new
###########################################################################
#Problem 5
def encrypt(start, end):
    '''
    Functions:
    takes a phrase and encrypts it with a key.
    
    Parameters:
    start: The orginal phrase
    end: The key to encrypt by.
    
    Returns:
    An encrypted version of the orginal phrase.
    '''
    sub_dict = {}
    norm_key = 'abcdefghijklmnopqrstuvwxyz'
    sub_key = 'zyxwvutsrqponmlkjihgfedcba'
    for i in range(len(norm_key)):
        sub_dict[norm_key[i]] = sub_key[i]
            
    new = ''
    for c in start:
        if c in sub_dict:
            new += sub_dict[c]
        else:
            new += c
    
    return new
########################################################
#Problem 6
def decrypt(s, sub):
    '''
    Function:g
    Decrypts message that was encrypted with a certin key in the last problem
    
    Parameter:
    s: string thats encrypted
    sub: The substitution key
    
    Returns:
    A decrypted version of the string.
    '''
    sub_dict = {}
    encrypt_key = 'zyxwvutsrqponmlkjihgfedcba'
    alpha_key = 'abcdefghijklmnopqrstuvwxyz'
    
    for i in range(len(alpha_key)):
        sub_dict[encrypt_key[i]] = alpha_key[i]
        
    new = ''
    for c in s:
        if c in sub_dict:
            new += sub_dict[c]
        else:
            new += c
            
    return new 
    
def main():
    reverse_string('batman')
    remove_character('stop', 'p')
    is_palindromes('racecar')
    is_palindromes('tacos')
    remove_string('this is words', 'is')
    encrypt('tacotruck', 'zyxwvutsrqponmlkjihgfedcba')
    t = encrypt('tacotruck', 'zyxwvutsrqponmlkjihgfedcba')
    decrypt(t, 'abcdefghijklmnopqrstuvwxyz')
    
main()