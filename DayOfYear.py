"""
Name:Taylor Stokes
Date:01/10/2026
Assignment:Module1:Day of Year
Due Date:01/11/2026
About this project: The first module of this class is a program to take a date input from the
user and output the day of the year.
Assumptions: I believe this project will require an algorithm to solve the specific date of the year,
and it will require input validation for the user input.
All work below was performed by Taylor Stokes """
from os import supports_fd


def is_leap_year(year):
    year = int(year)
    if year % 4 == 0 and year % 100 != 0:
        return True
    elif year % 400 == 0:
        return True
    else:
        return False

def day_of_year(month, day, year, leap_year):
    total_days = 0

    if leap_year:
        feb = 29
    else:
        feb = 28

    sep, apr, jun, nov = 30, 30, 30, 30
    jan, dec, mar, may, aug, octo, jul = 31, 31, 31, 31, 31, 31, 31

    months = {"1":jan,"2":feb,"3":mar,"4":apr,"5":may,"6":jun,"7":jul,"8":aug,"9":sep,"10":octo,"11":nov,"12":dec}

    for item in months:
        if month != int(item) and month > int(item):
            total_days += months[item]

    total_days += int(day)

    num = total_days
    pos_nums = []
    while num != 0:
        pos_nums.append(num % 10)
        num = num // 10

    if len(pos_nums) > 1:
        if pos_nums[1] == 1:
            suffix = "th"
        else:
            if pos_nums[0] == 1:
                suffix = "st"
            elif pos_nums[0] == 2:
                suffix = "nd"
            elif pos_nums[0] == 3:
                suffix = "rd"
            else:
                suffix = "th"
    else:
        if pos_nums[0] == 1:
            suffix = "st"
        elif pos_nums[0] == 2:
            suffix = "nd"
        elif pos_nums[0] == 3:
            suffix = "rd"
        else:
            suffix = "th"


    print(str(month) + "/" + str(day) + "/" + str(year) + " is a " + day_of_week(month, day, year) + " and the " + str(total_days) + suffix + " day of the year.")

def validate_input():
    not_valid = True
    is_format_good = False

    month = ""
    day = ""
    year = ""

    while not_valid:
        print("Enter in a date (m/d/yyy): ", end=" ")
        user_date_input = input()

        date = user_date_input.split("/")

        if len(date) != 3:
             print ("Format error: (m/d/yyyy)")
             is_format_good = False
        else:
            for item in date:
               is_format_good = True
               if item == "" or item.isdigit() != True:
                   is_format_good = False
                   print("Format error: (m/d/yyyy)")
                   break

        if is_format_good:
            month = date[0]
            day = date[1]
            year = date[2]

            if int(month) < 1 or int(month) > 12:
                is_format_good = False
                print("Month: " + str(month) + " is out of range")

            if int(day) < 1 or int(day) > 31:
                is_format_good = False
                print("Day: " + str(day) + " is out of range")

            if int(year) < 1600 or int(year) > 2100:
                is_format_good = False
                print("year: " + str(year) + " is out of range")

            if is_format_good:
                not_valid = False

    day_of_year(int(month),int(day), int(year),is_leap_year(int(year)))

def day_of_week(month, day, year):
    num = year
    pos_nums = []
    while num != 0:
        pos_nums.append(num % 10)
        num = num // 10

    jstring = str(pos_nums[3]) + str(pos_nums[2])
    kstring = str(pos_nums[1]) + str(pos_nums[0])

    j = int(jstring)
    k = int(kstring)
    m = month
    q = day

    if m == 1:
        m = 13
        k -= 1
    elif m == 2:
        m = 14
        k -= 1

    h = (q+26*(m+1)//10+k+k//4+j//4+5*j) % 7
    dayofweek = ["Saturday","Sunday","Monday","Tuesday","Wednesday","Thursday","Friday"]

    return dayofweek[h]

if __name__ == '__main__':
    validate_input()