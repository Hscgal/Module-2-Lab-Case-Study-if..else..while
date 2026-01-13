# Writer: Harrison Scgalski
# File: StudentHonorsCheck.py
# Description: This program accepts student names and GPAs then checks whether 
# the student qualifies for Honor Roll and the Dean's List.

last_name = input(str("Please enter student last name or ZZZ to exit:\n"))
while last_name != "ZZZ":
    first_name = input(str("please enter student first name:\n"))
    GPA = float(input("Please enter student GPA:\n"))
    if GPA >= 3.25: # Honor roll GPA is 3.25 or higher
        print("{} {} has made Honor Roll".format(first_name,last_name))    
        if GPA >= 3.5: # Dean's List GPA is 3.5 or higher
            print("{} {} has made the Dean's List".format(first_name, last_name)) 
    else:
        print("{} {} did not qualify for Honor Roll or the Deans List".format(first_name, last_name))
    last_name = input(str("please enter next student last name or ZZZ to exit:\n"))    
print("Exiting Application")


