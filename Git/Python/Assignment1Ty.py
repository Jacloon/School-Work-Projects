########################################################
########################################################
#
#Your name:Ty Jackson
#
#Names of people you consulted
#for this assignment(if None, say None): None
#
#I affirm that I have not violated the
#Academic Integrity policies detailed in the syllabus
#
########################################################
########################################################
#The first section of code welcomes the user and gathers input to be used.
print('Welcome to the travel advisor program!')
current_hour = int(input("Please enter the current hour of time using 24-hour format: "))
current_minute = int(input("Please enter the current minutes of time: "))
distance = int(input("Please enter the distance to the destination in miles: "))
speed = int(input("Please enter the speed in miles/hour: "))
print()

#This is the math to find how long the flight will take in minutes and hours. 
travel_hours = distance//speed
travel_minutes = distance%speed

#More math to reach the actual travel minutes. 
travel_minutes = (travel_minutes/speed)*60
travel_minutes = round(travel_minutes)

#Math to find end minute using remainders. 
end_minute = current_minute + travel_minutes
remain = end_minute//60
end_minute = end_minute%60
end_minute = format(end_minute,"02d")

#Math to find the end hour. 
end_hour = current_hour + travel_hours + remain

#Prints out the users travel report. 
print("Current time is " +str(current_hour)+':'+str(current_minute))
print("Distance to destination is "+str(distance)+"miles")
print("Travel speed is "+str(speed)+" miles/hour")
print("Travel time remaining: "+str(travel_hours)+' hours '+str(travel_minutes)+" minutes")
print("You will reach your destination at "+str(end_hour)+":"+str(end_minute))


