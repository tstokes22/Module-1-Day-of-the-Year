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

def is_leap_year(y):
    """
    Handy function to make finding leap year easy.
    :param y: year
    :return: Returns true or false if specified year is a leap year.
    """

    # y is the parameter from my input which comes in as a string
    y = int(y)

    # A leap year occurs every 4 years unless it is a century year
    if y % 4 == 0 and y % 100 != 0:
        return True
    elif y % 400 == 0:
        return True
    else:
        return False

def get_day_of_year(m, d, y):
    """
    This function gets the day of the year based on a specified date.
    :param m: month
    :param d: day
    :param y: year
    :return: Returns day of the year, specified date, and suffix of date.
    """

    total_days = 0
    date = f"{m}/{d}/{y}"

    if is_leap_year(y):
        feb = 29
    else:
        feb = 28

    sep, apr, jun, nov = 30, 30, 30, 30
    jan, dec, mar, may, aug, octo, jul = 31, 31, 31, 31, 31, 31, 31

    months = {"1":jan,"2":feb,"3":mar,"4":apr,"5":may,"6":jun,"7":jul,"8":aug,"9":sep,"10":octo,"11":nov,"12":dec}

    # Sum days from all months preceding the current month
    for item in months:
        if int(m) != int(item) and int(m) > int(item):
            total_days += months[item]

    # Sum total days from adding months with the day of the month
    total_days += int(d)

    # List of total days by each digit (pos_nums[0] is ones place, pos_nums[1] is 10's place...)
    num = total_days
    pos_nums = []
    while num != 0:
        pos_nums.append(num % 10)
        num = num // 10

    # Suffix logic days ending in 1, 2, 3 are st, nd, rd except for 11, 12, 13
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

    return total_days, date, suffix

def get_day_of_week(m, d, y):
    """
    This function finds the day of the week from a specified date.
    :param m: month
    :param d: day
    :param y: year
    :return: Returns a string value of the day of the week.
    """
    num = int(y)

    # List of year by each digit (pos_nums[0] is ones place, pos_nums[1] is 10's place...)
    pos_nums = []
    while num != 0:
        pos_nums.append(num % 10)
        num = num // 10

    # Combines individual year digits together from list of year to create separate century and year
    century = str(pos_nums[3]) + str(pos_nums[2])
    year = str(pos_nums[1]) + str(pos_nums[0])

    j = int(century)
    k = int(year)
    m = int(m)
    q = int(d)

    if m == 1:
        m = 13
        k -= 1
    elif m == 2:
        m = 14
        k -= 1

    # Equation to find day of the week
    h = (q+26*(m+1)//10+k+k//4+j//4+5*j) % 7
    dayofweek = ["Saturday","Sunday","Monday","Tuesday","Wednesday","Thursday","Friday"]

    return dayofweek[h]

def get_valid_input():
    """
    This function prompts the user to input a valid date and only returns if it is valid.
    :return: A tuple containing three strings values (m, d, y).
    """
    not_valid = True
    is_format_good = False

    month = ""
    day = ""
    year = ""

    while not_valid:
        print("Enter in a date     (m/d/yyyy): ", end=" ")
        user_date_input = input()

        date = user_date_input.split("/")

        # If length of date is more than 3, format is not (m/d/yyy) with "/" as separator length should always be 3
        if len(date) != 3:
             print("Date format error!")
             print()
             is_format_good = False
        else:
            for item in date:
               is_format_good = True
               # Empty strings are always wrong format in date tuple
               if item == "" or item.isdigit() != True:
                   is_format_good = False
                   print("Date format error!")
                   print()
                   break

        # Must be checked to not go out of bounds
        if is_format_good:
            month = date[0]
            day = date[1]
            year = date[2]

            if is_leap_year(year):
                feb = 29
            else:
                feb = 28

            monthdays = [0, 31, feb, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

            # Constants for ranges of m, d, y
            if int(month) < 1 or int(month) > 12:
                is_format_good = False
                print("Month: " + str(month) + " is out of range")

            if int(day) < 1 or int(day) > monthdays[int(month)]:
                is_format_good = False
                print("Day: " + str(day) + " is out of range")

            if int(year) < 1600 or int(year) > 2100:
                is_format_good = False
                print("year: " + str(year) + " is out of range")

            if is_format_good:
                not_valid = False

    return month, day, year

if __name__ == '__main__':
    m, d, y = get_valid_input()
    dayOfWeek = get_day_of_week(m, d, y)
    dayOfYear, inputDate, dateSuffix = get_day_of_year(m, d, y)

    print(f"{inputDate} is a {dayOfWeek} and the {dayOfYear}{dateSuffix} day of the year.")
