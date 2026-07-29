########################################################
########################################################
#
#Your name: Ty Jackson
#
#Names of people you consulted
#for this assignment(if None, say None): None.
#
#I affirm that I have not violated the
#Academic Integrity policies detailed in the syllabus
#
########################################################
########################################################
#Problem 1
def is_leap_year(year):
    '''
    Function:
    determins if the given year is a leap year
    
    parameters:
    year: The year which you want to test
    
    returns:
    Returns true or false based on if it is a leap year or not.
    '''
    if year%4 == 0:
        if year%100 == 0 and year%400 != 0:
            return False
        else:
            return True
    else:
        return False
    
##########################################################
#Problem 2
def convert_to_date_simple(day_num, year):
    '''
    Function:
    Converts the given day number and year into a date.
    
    parameters:
    day_num: The day number you would like.
    year: The year number you would like.
    
    returns:
    The date written out with day month and year.
    '''
    if day_num > 0 and day_num <= 31:
        month='January'
        return month, day_num, year
    
    elif day_num > 31 and day_num <= 59:
        day_num = day_num - 31
        month = 'Febuary'
        return month, day_num, year
    
    elif day_num > 59 and day_num <= 90:
        day_num = day_num - 59
        month = 'March'
        return month, day_num, year
    
    elif day_num > 90 and day_num <= 120:
        day_num = day_num - 90
        month = 'April'
        return month, day_num, year
    
    elif day_num > 120 and day_num <= 151:
        day_num = day_num - 120
        month = 'May'
        return month, day_num, year
    
    elif day_num > 151 and day_num <= 181:
        day_num = day_num - 151
        month = 'June'
        return month, day_num, year
    
    elif day_num > 181 and day_num <= 212:
        day_num = day_num - 181
        month = 'July'
        return month, day_num, year
    
    elif day_num > 212 and day_num <= 243:
        day_num = day_num - 212
        month = 'August'
        return month, day_num, year
    
    elif day_num > 243 and day_num <= 273:
        day_num = day_num - 243
        month = 'September'
        return month, day_num, year
    
    elif day_num > 273 and day_num <= 304:
        day_num = day_num - 273
        month = 'October'
        return month, day_num, year
    
    elif day_num > 304 and day_num <= 334:
        day_num = day_num - 304
        month = 'November'
        return month, day_num, year
    
    elif day_num > 334 and day_num <= 365:
        day_num = day_num - 334
        month = 'December'
        return month, day_num, year
##################################################################
#Problem 3
def convert_to_date(day_num, year):
    '''
    function:
    Convert the given day number and year into a written date with consideration for leap years.
    
    parameters:
    day_num: The day number of the year you would like to use.
    year: The year you would like to use.
    
    return:
    The written out date with month day and year.
    '''
    if is_leap_year(year) == False:
        if day_num > 0 and day_num <= 31:
            month= 'January'
            return month, day_num, year
        
        elif day_num > 31 and day_num <= 59:
            day_num = day_num - 31
            month = 'Febuary'
            return month, day_num, year
        
        elif day_num > 59 and day_num <= 90:
            day_num = day_num - 59
            month = 'March'
            return month, day_num, year
        
        elif day_num > 90 and day_num <= 120:
            day_num = day_num - 90
            month = 'April'
            return month, day_num, year
        
        elif day_num > 120 and day_num <= 151:
            day_num = day_num - 120
            month = 'May'
            return month, day_num, year
        
        elif day_num > 151 and day_num <= 181:
            day_num = day_num - 151
            month = 'June'
            return month, day_num, year
        
        elif day_num > 181 and day_num <= 212:
            day_num = day_num - 181
            month = 'July'
            return month, day_num, year
        
        elif day_num > 212 and day_num <= 243:
            day_num = day_num - 212
            month = 'August'
            return month, day_num, year
        
        elif day_num > 243 and day_num <= 273:
            day_num = day_num - 243
            month = 'September'
            return month, day_num, year
        
        elif day_num > 273 and day_num <= 304:
            day_num = day_num - 273
            month = 'October'
            return month, day_num, year
        
        elif day_num > 304 and day_num <= 334:
            day_num = day_num - 304
            month = 'November'
            return month, day_num, year
        
        elif day_num > 334 and day_num <= 365:
            day_num = day_num - 334
            month = 'December'
            return month, day_num, year
        
        else:
            if day_num > 0 and day_num <= 31:
                month='January'
                return month, day_num, year
        
            elif day_num > 31 and day_num <= 60:
                day_num = day_num - 31
                month = 'Febuary'
                return month, day_num, year
        
            elif day_num > 60 and day_num <= 91:
                day_num = day_num - 60
                month = 'March'
                return month, day_num, year
        
            elif day_num > 91 and day_num <= 121:
                day_num = day_num - 91
                month = 'April'
                return month, day_num, year
        
            elif day_num > 121 and day_num <= 152:
                day_num = day_num - 121
                month = 'May'
                return month, day_num, year
        
            elif day_num > 152 and day_num <= 182:
                day_num = day_num - 152
                month = 'June'
                return month, day_num, year
        
            elif day_num > 182 and day_num <= 213:
                day_num = day_num - 182
                month = 'July'
                return month, day_num, year
        
            elif day_num > 213 and day_num <= 244:
                day_num = day_num - 213
                month = 'August'
                return month, day_num, year
        
            elif day_num > 244 and day_num <= 274:
                day_num = day_num - 244
                month = 'September'
                return month, day_num, year
        
            elif day_num > 274 and day_num <= 305:
                day_num = day_num - 274
                month = 'October'
                return month, day_num, year
        
            elif day_num > 305 and day_num <= 335:
                day_num = day_num - 305
                month = 'November'
                return month, day_num, year
        
            elif day_num > 335 and day_num <= 366:
                day_num = day_num - 335
                month = 'December'
                return month, day_num, year
            
            

def main():
    print(is_leap_year(2017))
    
    print(convert_to_date_simple(273, 2017))
    
    print(convert_to_date(273, 2016))

    