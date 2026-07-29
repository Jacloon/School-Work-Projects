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
def lowercase_it(c):
    '''
    Function:
    Returns a SINGLE lowercase character
    
    Parameters:
    c: A character
    
    Returs:
    A lower case charcter
    '''
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lower = "abcdefghijklmnopqrstuvwxyz"
    
    for i in range(len(upper)):
        if c == upper[i]:
            return lower[i]
        
    return c
###########################################################
def process(text):
    '''
    Function:
    This function turns every letter lowercase and removes non letter characters
    
    Parameters:
    text: A piece of text
    
    Returns:
    returns fully lowercase characters and gets rid of non letters
    '''
    finished_text = ""
    for c in text:
        finished_text += lowercase_it(c)
        
    allowed = "abcdefghijklmnopqrstuvwxyz "
    processed_text = ""
    for c in finished_text:
        found = False
        
        for allowed_c in allowed:
            if c == allowed_c:
                processed_text += c
                found = True
                
        if not found:
            processed_text += ' '
            
    return processed_text
#############################################################
def word_freq_calc(filename):
    '''
    Function:
    provides two list one with each word in a file and the other with corrosponding frequency
    
    Parameters:
    filename: The filename
    
    Returns:
    Returns two list one of words and the other how many times thoes words appear.
    '''
    word_list = []  
    word_freq = []  
    
    file = open(filename, 'r')
    for line in file:
        text = line

        text = process(text)
        words = text.split()

        for word in words:
            word = word.strip()
            found = False
            
            for i in range(len(word_list)):
                if word_list[i] == word:
                    word_freq[i] += 1
                    found = True
            
            if not found:
                word_list.append(word)
                word_freq.append(1)

    file.close()

    return word_list, word_freq
#########################################################################
def main():
    words , freq = word_freq_calc('smallFish.txt')
    print(words, freq)
    print()
    print('#'*60)
    words , freq = word_freq_calc('bigFish.txt')
    print(words, freq)