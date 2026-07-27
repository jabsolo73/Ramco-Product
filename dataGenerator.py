import re
import random
import numpy as np
import math
import csv
import os
from datetime import date, timedelta, datetime
from dateutil.relativedelta import relativedelta
import calendar
from excel_utils import appendColumnAndSaveData
from common_object import Common_scenario, Common_object, Common_path
from common_object import Variable_not_resettable



def Num(exc):
    nos = re.search(r'\d+', exc).group()
    random_number = str(np.random.randint(10 ** (int(nos)-1), (10 ** (int(nos)))-1, dtype="int64"))
    return random_number
def Alpha(exc):
    chars = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's',
             't', 'u', 'v', 'w', 'x', 'y', 'z']
    limit = re.search(r'\d+', exc).group()
    randomlist = random.sample(range(0, 26), int(limit))
    result = "".join([chars[i] for i in randomlist])
    if 'ALPHA_L' in exc:
        result = result.lower()
    elif 'ALPHA_U' in exc:
        result = result.upper()
    return result
def AlphaNum(exc):
    chars = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's',
             't', 'u', 'v', 'w', 'x', 'y', 'z']
    limit = re.search(r'\d+', exc).group()
    lchars = math.floor(int(limit) / 2)
    lnums = int(limit) - lchars
    randomlist1 = random.sample(range(0, 26), lchars)
    randomlist2 = random.sample(range(0, 10), lnums)
    result1 = "".join([chars[i] for i in randomlist1])
    result2 = "".join([str(i) for i in randomlist2])
    result_ = result1 + result2
    result = ''.join(random.sample(result_, len(result_)))
    if 'ALPHANUM_L' in exc:
        result = result.lower()
    elif 'ALPHANUM_U' in exc:
        result = result.upper()
    return result
def custom_value(exc):
    result = re.search(r'[(].*[)]', exc).group().replace('(', '').replace(')', '')
    return result

class randomClass:
    def __init__(self, execute):
        self.execute = execute
        arguments = re.findall(r'{(.*?)}', self.execute)[0].split(',')
        self.arguments = arguments
        self.chars = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's',
                      't', 'u', 'v', 'w', 'x', 'y', 'z']
    def randomNum(self):
        nos = re.search(r'\d+', self.arguments[0]).group()
        random_number = str(np.random.randint(10 ** (int(nos)-1), (10 ** (int(nos)))-1, dtype="int64"))
        return random_number
    def randomAlpha(self):
        limit = re.search(r'\d+', self.arguments[0]).group()
        randomlist = random.sample(range(0, 26), int(limit))
        result = "".join([self.chars[i] for i in randomlist])
        if 'ALPHA_L' in self.arguments[0]:
            result = result.lower()
        elif 'ALPHA_U' in self.arguments[0]:
            result = result.upper()
        return result
    def randomAlphaNum(self):
        limit = re.search(r'\d+', self.arguments[0]).group()
        lchars = math.floor(int(limit) / 2)
        lnums = int(limit) - lchars
        randomlist1 = random.sample(range(0, 26), lchars)
        randomlist2 = random.sample(range(0, 10), lnums)
        result1 = "".join([self.chars[i] for i in randomlist1])
        result2 = "".join([str(i) for i in randomlist2])
        result_ = result1 + result2
        result = ''.join(random.sample(result_, len(result_)))
        if 'ALPHANUM_L' in self.arguments[0]:
            result = result.lower()
        elif 'ALPHANUM_U' in self.arguments[0]:
            result = result.upper()
        return result
    def executeRandom(self):
        args = self.arguments
        result = ""
        for arg in args:
            if 'ALPHA_' in arg:
                arg_result = Alpha(arg)
                result = result + arg_result
            elif 'ALPHANUM_' in arg:
                arg_result = AlphaNum(arg)
                result = result + arg_result
            elif 'NUM' in arg:
                arg_result = Num(arg)
                result = result + arg_result
            elif 'CUST' in arg:
                arg_result = custom_value(arg)
                result = result + arg_result
        return result

class dateClass:
    def __init__(self, execute):
        self.execute = execute
        today = date.today()
        self.today = today
        arguments = re.findall(r'{(.*?)}', self.execute)[0].split(',')
        self.arguments = arguments

    def execute_working_weekends_ramco_holiday_exclude(self):
        match = re.search(r"\{(.*?)\}", self.execute)
        if not match:
            Variable_not_resettable.logger.info("Invalid Data generator format")
            raise ValueError("Invalid Data generator format, correct formate: WORKDAY-EXCLUDE-WEEKENDS-AND-RAMCO-HOLIDAY{TODAY_D/M/Y,start from,days}")

        generator_data = match.group(1)
        generator_data = generator_data.split(',')
        if len(generator_data) != 3:
            Variable_not_resettable.logger.info("Invalid Data generator format")
            raise ValueError("Invalid Data generator format, correct formate: WORKDAY-EXCLUDE-WEEKENDS-AND-RAMCO-HOLIDAY{TODAY_D/M/Y,start from,days}")
        
        input_date_formate, from_date_count, date_range_count = generator_data
        from_date_count = int(from_date_count)
        date_range_count = int(date_range_count)
        
        holiday_strings = Common_object.holidays
        
        if holiday_strings is None:
            Variable_not_resettable.logger.info("Holidays not found, check the input file Holidays.csv")
            raise ValueError("Holidays not found, check the input file Holidays.csv")

        converted_holidays = [
            datetime.strptime(date_str, "%d/%m/%Y").strftime("%Y-%m-%d")
            for date_str in holiday_strings
        ]

        today = datetime.today().date()

        direction = 1 if from_date_count > 0 else -1

        count = 0
        current = today

        while count < abs(from_date_count):
            current += timedelta(days=direction)
            current_str = (current.strftime("%Y-%m-%d"))
            if current_str in converted_holidays:
                current += timedelta(days=direction)
            if current.weekday() < 5:
                count += 1
                

        range_count = 0
        range_direction = 1 if date_range_count > 0 else -1


        current_str = (current.strftime("%Y-%m-%d"))
        if current_str in converted_holidays:
            current -= timedelta(days=range_direction)

        while range_count < abs(date_range_count):
            current += timedelta(days=range_direction)
            current_str = (current.strftime("%Y-%m-%d"))
            if current_str in converted_holidays:
                current += timedelta(days=range_direction)
            if current.weekday() < 5:
                range_count += 1

        print(f"Date after skipping {from_date_count} | {date_range_count} business days:", current.strftime("%Y-%m-%d"))
        
        # Define date format
        dateFormat = None
        if self.arguments[0] == "TODAY_D/M/Y":
            dateFormat = "%d/%m/%Y"
        elif self.arguments[0] == "TODAY_D-M-Y":
            dateFormat = "%d-%m-%Y"
        elif self.arguments[0] == "TODAY_D/Mon/Y":
            dateFormat = "%d/%b/%Y"
        elif self.arguments[0] == "TODAY_M/D/Y":
            dateFormat = "%m/%d/%Y"
        elif self.arguments[0] == "TODAY_M-D-Y":
            dateFormat = "%m-%d-%Y"
        elif self.arguments[0] == "TODAY_Y/M/D":
            dateFormat = "%Y/%m/%d"
        elif self.arguments[0] == "TODAY_Y-M-D":
            dateFormat = "%Y-%m-%d"
        elif self.arguments[0] == "TODAY_D.M.Y":
            dateFormat = "%d.%m.%Y"
            
        return current.strftime(dateFormat)

    def calculate_working_date(self):
        # Define date format
        dateFormat = None
        if self.arguments[0] == "TODAY_D/M/Y":
            dateFormat = "%d/%m/%Y"
        elif self.arguments[0] == "TODAY_D-M-Y":
            dateFormat = "%d-%m-%Y"
        elif self.arguments[0] == "TODAY_D/Mon/Y":
            dateFormat = "%d/%b/%Y"
        elif self.arguments[0] == "TODAY_M/D/Y":
            dateFormat = "%m/%d/%Y"
        elif self.arguments[0] == "TODAY_M-D-Y":
            dateFormat = "%m-%d-%Y"
        elif self.arguments[0] == "TODAY_Y/M/D":
            dateFormat = "%Y/%m/%d"
        elif self.arguments[0] == "TODAY_Y-M-D":
            dateFormat = "%Y-%m-%d"
        elif self.arguments[0] == "TODAY_D.M.Y":
            dateFormat = "%d.%m.%Y"
    
        # Tamil Nadu Holidays (you can extend this list as needed)
        # tamil_nadu_holidays = [
        #     "01/01", "14/01", "26/01", "01/05", "15/08", "02/10", "25/12"  # Example fixed holidays
        # ]
    
        # Function to check if a date is a working day
        def is_working_day(date):
            # Exclude weekends (Saturday and Sunday)
            if date.weekday() in [5, 6]:  # 5 is Saturday, 6 is Sunday
                return False
            # Exclude public holidays
            if date.strftime("%d-%m-%Y") in Common_object.holidays:
                return False
            return True
    
        # Ensure the current date is a working day
        current_date = self.today
        while not is_working_day(current_date):
            current_date += timedelta(days=1)  # Move to the next day if it's not a working day
    
        # Extract the number of days to add or subtract
        if len(self.arguments) == 2:
            days_to_adjust = int(self.arguments[1])
        else:
            days_to_adjust = 0
    
        # Generate working days dynamically
        working_days = []
        days_count = abs(days_to_adjust)  # Total number of working days needed
        step = 1 if days_to_adjust >= 0 else -1  # Forward or backward adjustment
    
        while len(working_days) <= days_count:
            if is_working_day(current_date):
                working_days.append(current_date)
            current_date += timedelta(days=step)
    
        # Calculate the target date based on the working days list
        target_date = working_days[days_count]
    
        # Return the target date in the specified format
        return target_date.strftime(dateFormat)
        


    def executeholiday_excludeDate_and_save_data(self):
        # Define date format
        dateFormat = None
        if self.arguments[0] == "TODAY_D/M/Y":
            dateFormat = "%d/%m/%Y"
        elif self.arguments[0] == "TODAY_D-M-Y":
            dateFormat = "%d-%m-%Y"
        elif self.arguments[0] == "TODAY_D/Mon/Y":
            dateFormat = "%d/%b/%Y"
        elif self.arguments[0] == "TODAY_M/D/Y":
            dateFormat = "%m/%d/%Y"
        elif self.arguments[0] == "TODAY_M-D-Y":
            dateFormat = "%m-%d-%Y"
        elif self.arguments[0] == "TODAY_Y/M/D":
            dateFormat = "%Y/%m/%d"
        elif self.arguments[0] == "TODAY_Y-M-D":
            dateFormat = "%Y-%m-%d"
        elif self.arguments[0] == "TODAY_D.M.Y":
            dateFormat = "%d.%m.%Y"
        
        # Tamil Nadu Holidays (simplified list for the example, you can add actual holiday dates)
        # tamil_nadu_holidays = [
        #     "01/01", "14/01", "26/01", "01/05", "15/08", "02/10", "25/12"  # Example fixed holidays
        # ]
        
        # Calculate the initial date
        if len(self.arguments) == 2:
            update = str(self.arguments[1]).strip().replace(" ", "")
            output_date = (self.today + timedelta(days=int(update))).strftime(dateFormat)
        else:
            output_date = self.today.strftime(dateFormat)

        # Function to check if the date is a weekend or holiday
        def is_excluded_date(date):
            # Check for Saturday (5) or Sunday (6)
            if date.weekday() in [5, 6]:  # 5 is Saturday, 6 is Sunday
                return True
            # Check for holidays
            holiday_str = date.strftime("%d-%m-%Y")
            if holiday_str in Common_object.holidays:
                return True
            return False

        # If the generated date is a weekend or a holiday, move to the next working day
        result_date = datetime.strptime(output_date, dateFormat)
        while is_excluded_date(result_date):
            result_date += timedelta(days=1)  # Move to the next day if it's excluded
        appendColumnAndSaveData(Common_scenario.data_provider_num,result_date.strftime(dateFormat))
        # Return the result as a string formatted date
        return result_date.strftime(dateFormat)
    

    def executeholiday_excludeDate(self):
        # Define date format
        dateFormat = None
        if self.arguments[0] == "TODAY_D/M/Y":
            dateFormat = "%d/%m/%Y"
        elif self.arguments[0] == "TODAY_D-M-Y":
            dateFormat = "%d-%m-%Y"
        elif self.arguments[0] == "TODAY_D/Mon/Y":
            dateFormat = "%d/%b/%Y"
        elif self.arguments[0] == "TODAY_M/D/Y":
            dateFormat = "%m/%d/%Y"
        elif self.arguments[0] == "TODAY_M-D-Y":
            dateFormat = "%m-%d-%Y"
        elif self.arguments[0] == "TODAY_Y/M/D":
            dateFormat = "%Y/%m/%d"
        elif self.arguments[0] == "TODAY_Y-M-D":
            dateFormat = "%Y-%m-%d"
        elif self.arguments[0] == "TODAY_D.M.Y":
            dateFormat = "%d.%m.%Y"
        
        # Tamil Nadu Holidays (simplified list for the example, you can add actual holiday dates)
        # tamil_nadu_holidays = [
        #     "01/01", "14/01", "26/01", "01/05", "15/08", "02/10", "25/12"  # Example fixed holidays
        # ]
        
        # Calculate the initial date
        if len(self.arguments) == 2:
            update = str(self.arguments[1]).strip().replace(" ", "")
            output_date = (self.today + timedelta(days=int(update))).strftime(dateFormat)
        else:
            output_date = self.today.strftime(dateFormat)

        # Function to check if the date is a weekend or holiday
        def is_excluded_date(date):
            # Check for Saturday (5) or Sunday (6)
            if date.weekday() in [5, 6]:  # 5 is Saturday, 6 is Sunday
                return True
            # Check for holidays
            holiday_str = date.strftime("%d-%m-%Y")
            if holiday_str in Common_object.holidays:
                return True
            return False

        # If the generated date is a weekend or a holiday, move to the next working day
        result_date = datetime.strptime(output_date, dateFormat)
        while is_excluded_date(result_date):
            result_date += timedelta(days=1)  # Move to the next day if it's excluded

        # Return the result as a string formatted date
        return result_date.strftime(dateFormat)
    

    def executesatsun_includeDate(self):
         # Define date format
        dateFormat = None
        if self.arguments[0] == "TODAY_D/M/Y":
            dateFormat = "%d/%m/%Y"
        elif self.arguments[0] == "TODAY_D-M-Y":
            dateFormat = "%d-%m-%Y"
        elif self.arguments[0] == "TODAY_D/Mon/Y":
            dateFormat = "%d/%b/%Y"
        elif self.arguments[0] == "TODAY_M/D/Y":
            dateFormat = "%m/%d/%Y"
        elif self.arguments[0] == "TODAY_M-D-Y":
            dateFormat = "%m-%d-%Y"
        elif self.arguments[0] == "TODAY_Y/M/D":
            dateFormat = "%Y/%m/%d"
        elif self.arguments[0] == "TODAY_Y-M-D":
            dateFormat = "%Y-%m-%d"
        elif self.arguments[0] == "TODAY_D.M.Y":
            dateFormat = "%d.%m.%Y"
        
         # Calculate the initial date
        if len(self.arguments) == 2:
            update = str(self.arguments[1]).strip().replace(" ", "")
            output_date = (self.today + timedelta(days=int(update))).strftime(dateFormat)
        else:
            output_date = self.today.strftime(dateFormat)
        # Regular expression to match "SATURDAYSUNDAY+" or "SATURDAYSUNDAY-"
        match = re.findall(r'SATURDAYSUNDAY[+-]',  self.execute)

        # Output the matched result
        if match:
            if "+" in match[0]:
                sign="+"
            elif "-" in match[0]:
                sign="-"  # Should output 'SATURDAYSUNDAY+' or 'SATURDAYSUNDAY-'
        else:
            Variable_not_resettable.logger.info("No match found")

                
        # Helper function to find next Saturday or Sunday
        def find_next_saturday_sunday(start_date, forward=True):
            current_date = start_date
            days_to_move = 1 if forward else -1
            while current_date.weekday() not in [5, 6]:  # 5 is Saturday, 6 is Sunday
                current_date += timedelta(days=days_to_move)
            return current_date
         # If the generated date is a weekend or a holiday, move to the next working day
        result_date = datetime.strptime(output_date, dateFormat)
        # Calculate the target date
        if sign == "+":
            result_date = find_next_saturday_sunday(result_date, forward=True)
        elif sign == "-":
            result_date = find_next_saturday_sunday(result_date, forward=False)

        # Return the formatted date string
        return result_date.strftime(dateFormat)


    def executeDate(self):
        # print(self.arguments)
        dateFormat = None
        if self.arguments[0] == "TODAY_D/M/Y":
            dateFormat = "%d/%m/%Y"
        elif self.arguments[0] == "TODAY_D-M-Y":
            dateFormat = "%d-%m-%Y"
        elif self.arguments[0] == "TODAY_D/Mon/Y":
            dateFormat = "%d/%b/%Y"
        elif self.arguments[0] == "TODAY_M/D/Y":
            dateFormat = "%m/%d/%Y"
        elif self.arguments[0] == "TODAY_M-D-Y":
            dateFormat = "%m-%d-%Y"
        elif self.arguments[0] == "TODAY_Y/M/D":
            dateFormat = "%Y/%m/%d"
        elif self.arguments[0] == "TODAY_Y-M-D":
            dateFormat = "%Y-%m-%d"
        elif self.arguments[0] == "TODAY_D.M.Y":
            dateFormat = "%d.%m.%Y"
        elif self.arguments[0] == "TODAY_D-Mon-Y":
            dateFormat = "%d-%b-%Y"
        

        if len(self.arguments) == 2:
            update = str(str(self.arguments[1]).strip()).replace(" ", "")
            output_date = (self.today + timedelta(days=int(update))).strftime(dateFormat)
        else:
            output_date = self.today.strftime(dateFormat)
        return output_date
    
    def weekday(self):
        # Example Holidays (you can extend this list as needed)
        # tamil_nadu_holidays = [
        #     "01/01", "14/01", "26/01", "01/05", "15/08", "02/10", "25/12"  # Example fixed holidays
        # ]

        def is_holiday(date):
            return date.strftime("%d-%m-%Y") in Common_object.holidays
        
        # Function to get the next required weekday (avoiding holidays)
        def find_next_required_day(start_date, target_weekday):
            while True:
                start_date += timedelta(days=1)  # Move forward by 1 day
                if not is_holiday(start_date) and start_date.weekday() == target_weekday:  # Check if it is the correct weekday
                    return start_date

        # Function to get the previous required weekday (avoiding holidays)
        def find_previous_required_day(start_date, target_weekday):
            while True:
                start_date -= timedelta(days=1)  # Move backward by 1 day
                if not is_holiday(start_date) and start_date.weekday() == target_weekday:  # Check if it is the correct weekday
                    return start_date

        # Weekday name to weekday number (0=Monday, 1=Tuesday, ..., 6=Sunday)
        weekday_mapping = {
            "MONDAY": 0, "TUESDAY": 1, "WEDNESDAY": 2, "THURSDAY": 3, "FRIDAY": 4, "SATURDAY": 5, "SUNDAY": 6
        }

        # Regular expression to match WEEKDAY+ or WEEKDAY-
        match = re.findall(r'WEEKDAY([+-])', self.execute)
        day_match = re.findall(r':([A-Za-z]+):', self.execute)  # Extract the day name (e.g., 'FRIDAY')

        # If a weekday and sign are found
        if match and day_match:
            sign = match[0]  # "+" or "-"
            target_day = day_match[1].upper()  # Day (e.g., "FRIDAY")
            
            # Ensure valid weekday
            if target_day not in weekday_mapping:
                Variable_not_resettable.logger.info(f"Invalid day provided: {target_day}")
                return None
            
            target_weekday = weekday_mapping[target_day]
        else:
            Variable_not_resettable.logger.info("Invalid input format")
            return None

        # Define date format based on input
        dateFormat = None
        if self.arguments[0] == "TODAY_D/M/Y":
            dateFormat = "%d/%m/%Y"
        elif self.arguments[0] == "TODAY_D-M-Y":
            dateFormat = "%d-%m-%Y"
        elif self.arguments[0] == "TODAY_D/Mon/Y":
            dateFormat = "%d/%b/%Y"
        elif self.arguments[0] == "TODAY_M/D/Y":
            dateFormat = "%m/%d/%Y"
        elif self.arguments[0] == "TODAY_M-D-Y":
            dateFormat = "%m-%d-%Y"
        elif self.arguments[0] == "TODAY_Y/M/D":
            dateFormat = "%Y/%m/%d"
        elif self.arguments[0] == "TODAY_Y-M-D":
            dateFormat = "%Y-%m-%d"
        elif self.arguments[0] == "TODAY_D.M.Y":
            dateFormat = "%d.%m.%Y"

        # Process the date input argument
        if len(self.arguments) == 2:
            update = str(self.arguments[1]).strip().replace(" ", "")
            output_date = (self.today + timedelta(days=int(update))).strftime(dateFormat)
        else:
            output_date = self.today.strftime(dateFormat)

        # Convert output_date to datetime object for manipulation
        result_date = datetime.strptime(output_date, dateFormat)

        # Check if the required day is today and if today is not a holiday
        if result_date.weekday() == target_weekday:
            if not is_holiday(result_date):
                return result_date.strftime(dateFormat)
            else:
                # If today is a holiday, find the next or previous weekday
                if sign == "+":
                    result_date = find_next_required_day(result_date, target_weekday)
                elif sign == "-":
                    result_date = find_previous_required_day(result_date, target_weekday)

        else:
            # If not today, calculate the target date based on the sign
            if sign == "+":
                result_date = find_next_required_day(result_date, target_weekday)
            elif sign == "-":
                result_date = find_previous_required_day(result_date, target_weekday)

        # Return the final date
        return result_date.strftime(dateFormat)

    def publicholidayIncluded(self):
        # Example Tamil Nadu Holidays (you can extend this list as needed)
        # tamil_nadu_holidays = [
        #     "01/01", "14/01", "26/01", "01/05", "15/08", "02/10", "25/12"  # Example fixed holidays
        # ]

        def is_holiday(date):
            return date.strftime("%d-%m-%Y") in Common_object.holidays

        def find_valid_date(start_date, days_offset):
            max_iterations = 365  # Limit the number of iterations to prevent infinite loops
            iterations = 0
            while iterations < max_iterations:
                result_date = start_date + timedelta(days=days_offset)
                if (result_date.year == start_date.year and
                    not is_holiday(result_date) and
                    result_date.weekday() not in [5, 6]):
                    return result_date
                iterations += 1
            raise ValueError("Unable to find a valid date within the same year")

        # Extract the numerical value from the arguments
        if len(self.arguments) == 2:
            try:
                days_offset = int(self.arguments[1])
            except ValueError:
                Variable_not_resettable.logger.info("Invalid numerical value provided")
                return None
        else:
            # If no numerical value is provided, return a random public holiday
            random_holiday_str = random.choice(Common_object.holidays)
            random_holiday_date = datetime.strptime(random_holiday_str, "%d-%m-%Y")
            return random_holiday_date.strftime("%d-%m-%Y")

        # Define date format based on input
        dateFormat = None
        if self.arguments[0] == "TODAY_D/M/Y":
            dateFormat = "%d/%m/%Y"
        elif self.arguments[0] == "TODAY_D-M-Y":
            dateFormat = "%d-%m-%Y"
        elif self.arguments[0] == "TODAY_D/Mon/Y":
            dateFormat = "%d/%b/%Y"
        elif self.arguments[0] == "TODAY_M/D/Y":
            dateFormat = "%m/%d/%Y"
        elif self.arguments[0] == "TODAY_M-D-Y":
            dateFormat = "%m-%d-%Y"
        elif self.arguments[0] == "TODAY_Y/M/D":
            dateFormat = "%Y/%m/%d"
        elif self.arguments[0] == "TODAY_Y-M-D":
            dateFormat = "%Y-%m-%d"
        elif self.arguments[0] == "TODAY_D.M.Y":
            dateFormat = "%d.%m.%Y"

        # Pick a random public holiday
        while True:
            random_holiday_str = random.choice(Common_object.holidays)
            random_holiday_date = datetime.strptime(random_holiday_str, "%d-%m-%Y")

            # Calculate the target date based on the numerical value
            try:
                result_date = find_valid_date(random_holiday_date, days_offset)
                break
            except ValueError:
                continue

        # Return the final date
        return result_date.strftime(dateFormat)

    def workingday(self):
        # Example Tamil Nadu Holidays (you can extend this list as needed)
        # tamil_nadu_holidays = [
        #     "01/01", "14/01", "26/01", "01/05", "15/08", "02/10", "25/12"  # Example fixed holidays
        # ]

        def is_holiday(date):
            return date.strftime("%d-%m-%Y") in Common_object.holidays

        def is_working_day(date):
            return not is_holiday(date) and date.weekday() not in [5, 6]  # Exclude Saturdays and Sundays

        # Extract the days, months, and years from the execute string
        match = re.search(r'EXECUTE:DATE:WORKINGDAY:(\d+):([+-]?\w+):(\d+):FORMAT', self.execute)
        if match:
            days, month_str, years = match.groups()
            days = int(days)
            years = int(years)
            # Convert month name to month number if necessary
            if month_str.isdigit() or (month_str.startswith('-') and month_str[1:].isdigit()):
                months = int(month_str)
                result_date = self.today.replace(year=self.today.year + years)
                result_date = result_date + timedelta(days=months * 30)  # Adjust by months
            else:
                try:
                    months = datetime.strptime(month_str, "%B").month
                    result_date = self.today.replace(year=self.today.year + years, month=months)
                except ValueError:
                    Variable_not_resettable.logger.info("Invalid month name provided. Expected full month name (e.g., 'January').")
                    return None
        else:
            Variable_not_resettable.logger.info("Invalid format provided. Expected format is EXECUTE:DATE:WORKINGDAY:days:months:years:FORMAT")
            return None

        # Define date format based on input
        dateFormat = None
        if self.arguments[0] == "TODAY_D/M/Y":
            dateFormat = "%d/%m/%Y"
        elif self.arguments[0] == "TODAY_D-M-Y":
            dateFormat = "%d-%m-%Y"
        elif self.arguments[0] == "TODAY_D/Mon/Y":
            dateFormat = "%d/%b/%Y"
        elif self.arguments[0] == "TODAY_M/D/Y":
            dateFormat = "%m/%d/%Y"
        elif self.arguments[0] == "TODAY_M-D-Y":
            dateFormat = "%m-%d-%Y"
        elif self.arguments[0] == "TODAY_Y/M/D":
            dateFormat = "%Y/%m/%d"
        elif self.arguments[0] == "TODAY_Y-M-D":
            dateFormat = "%Y-%m-%d"
        elif self.arguments[0] == "TODAY_D.M.Y":
            dateFormat = "%d.%m.%Y"

        # Collect all working days in the resulting month
        working_days = []
        current_date = result_date.replace(day=1)
        while current_date.month == result_date.month:
            if is_working_day(current_date):
                working_days.append(current_date)
            current_date += timedelta(days=1)

        # Pick the required number of working days from the collected list
        if days > len(working_days):
            Variable_not_resettable.logger.info("Not enough working days in the month")
            return None
        result_date = working_days[days - 1]

        # Return the final date
        return result_date.strftime(dateFormat)

    def holiday(self):
        # Example Tamil Nadu Holidays (you can extend this list as needed)
        # tamil_nadu_holidays = [
        #     "01/01", "14/01", "26/01", "01/05", "15/08", "02/10", "25/12"  # Example fixed holidays
        # ]

        def is_holiday(date):
            return date.strftime("%d-%m-%Y") in Common_object.holidays or date.weekday() in [5, 6]  # Include Saturdays and Sundays

        # Extract the days, months, and years from the execute string
        match = re.search(r'EXECUTE:DATE:HOLIDAY:(\d+):([+-]?\w+):(\d+):FORMAT', self.execute)
        if match:
            days, month_str, years = match.groups()
            days = int(days)
            years = int(years)
            # Convert month name to month number if necessary
            if month_str.isdigit() or (month_str.startswith('-') and month_str[1:].isdigit()):
                months = int(month_str)
                result_date = self.today.replace(year=self.today.year + years)
                result_date = result_date + timedelta(days=months * 30)  # Adjust by months
            else:
                try:
                    months = datetime.strptime(month_str, "%B").month
                    result_date = self.today.replace(year=self.today.year + years, month=months)
                except ValueError:
                    Variable_not_resettable.logger.info("Invalid month name provided. Expected full month name (e.g., 'January').")
                    return None
        else:
            Variable_not_resettable.logger.info("Invalid format provided. Expected format is EXECUTE:DATE:HOLIDAY:days:months:years:FORMAT")
            return None

        # Define date format based on input
        dateFormat = None
        if self.arguments[0] == "TODAY_D/M/Y":
            dateFormat = "%d/%m/%Y"
        elif self.arguments[0] == "TODAY_D-M-Y":
            dateFormat = "%d-%m-%Y"
        elif self.arguments[0] == "TODAY_D/Mon/Y":
            dateFormat = "%d/%b/%Y"
        elif self.arguments[0] == "TODAY_M/D/Y":
            dateFormat = "%m/%d/%Y"
        elif self.arguments[0] == "TODAY_M-D-Y":
            dateFormat = "%m-%d-%Y"
        elif self.arguments[0] == "TODAY_Y/M/D":
            dateFormat = "%Y/%m/%d"
        elif self.arguments[0] == "TODAY_Y-M-D":
            dateFormat = "%Y-%m-%d"
        elif self.arguments[0] == "TODAY_D.M.Y":
            dateFormat = "%d.%m.%Y"

        # Collect all holidays in the resulting month
        holidays = []
        current_date = result_date.replace(day=1)
        while current_date.month == result_date.month:
            if is_holiday(current_date):
                holidays.append(current_date)
            current_date += timedelta(days=1)

        # Pick the required number of holidays from the collected list
        if days > len(holidays):
            Variable_not_resettable.logger.info("Not enough holidays in the month")
            return None
        result_date = holidays[days - 1]

        # Return the final date
        return result_date.strftime(dateFormat)


class timeClass:
    def __init__(self, execute):
        self.execute = execute
        now = datetime.now()
        self.now = now
        arguments = re.findall(r'{(.*?)}', self.execute)[0]
        self.arguments = arguments
        H, M, S = 0, 0, 0
        if len(arguments) > 6:
            time_change = re.findall(r'[(](.*?)[)]', arguments)[0].split(',')
            H, M, S = "","",""
            for value in time_change:
                if 'H' in value:
                    H = value[:-1]
                    break
                else:
                    H = 0
            for value in time_change:
                if 'M' in value:
                    M = value[:-1]
                    break
                else:
                    M = 0
            for value in time_change:
                if 'S' in value:
                    S = value[:-1]
                    break
                else:
                    S = 0
        else:
            pass

        self.H = H
        self.M = M
        self.S = S

    def executeTime(self):
        timeFormat = None
        if "NOW_24" in self.arguments:
            timeFormat = (self.now + relativedelta(hours=int(self.H), minutes=int(self.M), seconds=int(self.S))).strftime("%H:%M:%S")
        elif "NOW_12" in self.arguments:
            timeFormat = (self.now + relativedelta(hours=int(self.H), minutes=int(self.M), seconds=int(self.S))).strftime("%I:%M:%S %p")
        return timeFormat


class datetimeClass:
    def __init__(self, execute):
        self.execute = execute
        today = date.today()
        self.today = today
        arguments = re.findall(r'{(.*?)}', self.execute)[0].split(';')
        self.date_arguments = arguments[0]

        now = datetime.now()
        self.now = now
        self.time_arguments = arguments[1]
        H, M, S = 0, 0, 0
        if len(self.time_arguments) > 6:
            time_change = re.findall(r'[(](.*?)[)]', self.time_arguments)[0].split(',')
            H, M, S = "", "", ""
            for value in time_change:
                if 'H' in value:
                    H = value[:-1]
                    break
                else:
                    H = 0
            for value in time_change:
                if 'M' in value:
                    M = value[:-1]
                    break
                else:
                    M = 0
            for value in time_change:
                if 'S' in value:
                    S = value[:-1]
                    break
                else:
                    S = 0
        else:
            pass

        self.H = H
        self.M = M
        self.S = S

    def executeDatetime(self):
        date_arguments = re.findall(r'[(](.*?)[)]', self.date_arguments)[0].split(',')
        dateFormat = ""
        if date_arguments[0] == "TODAY_D/M/Y":
            dateFormat = "%d/%m/%Y"
        elif date_arguments[0] == "TODAY_D-M-Y":
            dateFormat = "%d-%m-%Y"
        elif date_arguments[0] == "TODAY_D/Mon/Y":
            dateFormat = "%d/%b/%Y"
        elif date_arguments[0] == "TODAY_D.M.Y":
            dateFormat = "%d.%m.%Y"
        elif date_arguments[0] == "TODAY_M/D/Y":
            dateFormat = "%m/%d/%Y"

        if len(date_arguments) == 2:
            update = date_arguments[1]
            output_date = (self.today + timedelta(days=int(update))).strftime(dateFormat)
        else:
            output_date = self.today.strftime(dateFormat)

        timeFormat = None
        if "NOW_24" in self.time_arguments:
            timeFormat = (self.now + relativedelta(hours=int(self.H), minutes=int(self.M), seconds=int(self.S))).strftime("%H:%M:%S")
        elif "NOW_12" in self.time_arguments:
            timeFormat = (self.now + relativedelta(hours=int(self.H), minutes=int(self.M), seconds=int(self.S))).strftime("%I:%M:%S %p")
        elif "NOW_HM" in self.time_arguments:
            timeFormat = (self.now + relativedelta(hours=int(self.H), minutes=int(self.M), seconds=int(self.S))).strftime("%H:%M")
        output = output_date + " " + timeFormat
        return output


class monthClass:
    def __init__(self, execute):
        self.execute = execute
        today = date.today()
        self.today = today
        arguments = re.findall(r'{(.*?)}', self.execute)[0]
        self.arguments = arguments



    def executeMonth(self):
        date_formats = {
            "CurrentEndDate_D/M/Y": "%d/%m/%Y",
            "CurrentEndDate_D-M-Y": "%d-%m-%Y",
            "CurrentEndDate_D/Mon/Y": "%d/%b/%Y",
            "CurrentEndDate_M/D/Y": "%m/%d/%Y",
            "CurrentEndDate_M-D-Y": "%m-%d-%Y",
            "CurrentEndDate_Y/M/D": "%Y/%m/%d",
            "CurrentEndDate_Y-M-D": "%Y-%m-%d",
            "CurrentEndDate_D.M.Y": "%d.%m.%Y",
            "PreviousStartDate_D/M/Y": "%d/%m/%Y",
            "PreviousStartDate_D-M-Y": "%d-%m-%Y",
            "PreviousStartDate_D/Mon/Y": "%d/%b/%Y",
            "PreviousStartDate_M/D/Y": "%m/%d/%Y",
            "PreviousStartDate_M-D-Y": "%m-%d-%Y",
            "PreviousStartDate_Y/M/D": "%Y/%m/%d",
            "PreviousStartDate_Y-M-D": "%Y-%m-%d",
            "PreviousStartDate_D.M.Y": "%d.%m.%Y",
        }

        # Set the date format based on the argument
        dateFormat = date_formats.get(self.arguments, None)
        
        # Calculate the date based on the format
        if self.arguments.startswith("CurrentEndDate"):
            endDay = calendar.monthrange(self.today.year, self.today.month)[1]
            outputDate = f"{endDay}/{self.today.month:02d}/{self.today.year}"
        
        elif self.arguments.startswith("PreviousStartDate"):
            if self.today.month == 1:
                outputDate = f"01/12/{self.today.year - 1}"
            else:
                outputDate = f"01/{self.today.month - 1:02d}/{self.today.year}"
        
        # Format the output date if a format is defined
        if dateFormat and outputDate:
            outputDate = datetime.strptime(outputDate, "%d/%m/%Y").strftime(dateFormat)

        return outputDate


        # if self.arguments == "CurrentEndDate_D/M/Y":
        #     endDay = calendar.monthrange(self.today.year, self.today.month)[1]
        #     outputDate = str(endDay) + "/" + '{:02d}'.format(self.today.month) + "/" + str(self.today.year)
        # elif self.arguments == "PreviousStartDate_D/M/Y":
        #     if self.today.month == 1:
        #         outputDate = "01/12/" + str(self.today.year - 1)
        #     else:
        #         outputDate = "01" + "/" + '{:02d}'.format(self.today.month - 1) + "/" + str(self.today.year)
        # return outputDate


class financialYearClass:
    def __init__(self, execute):
        self.execute = execute
        today = date.today()
        self.today = today
        arguments = re.findall(r'{(.*?)}', self.execute)[0]
        self.arguments = arguments

    def executeFinancialYear(self):
        outputDate = None
        currentMonth = datetime.now().month
        # currentMonth = 12
        # if currentMonth == 1 or 2 or 3:
        if self.arguments == "CurrentStartDate_D/M/Y":
            if int(currentMonth) == 1 or int(currentMonth) == 2 or int(currentMonth) == 3:
                outputDate = "01/04/" + str(self.today.year - 1)
            else:
                outputDate = "01/04/" + str(self.today.year)
        elif self.arguments == "CurrentEndDate_D/M/Y":
            if int(currentMonth) == 1 or int(currentMonth) == 2 or int(currentMonth) == 3:
                outputDate = "31/03/" + str(self.today.year)
            else:
                outputDate = "31/03/" + str(self.today.year + 1)
        elif self.arguments == "PreviousStartDate_D/M/Y":
            if int(currentMonth) == 1 or int(currentMonth) == 2 or int(currentMonth) == 3:
                outputDate = "01/04/" + str(self.today.year - 2)
            else:
                outputDate = "01/04/" + str(self.today.year - 1)
        elif self.arguments == "PreviousEndDate_D/M/Y":
            if int(currentMonth) == 1 or int(currentMonth) == 2 or int(currentMonth) == 3:
                outputDate = "31/03/" + str(self.today.year - 1)
            else:
                outputDate = "31/03/" + str(self.today.year)
        return outputDate


def dataGenerator(execute):
    Variable_not_resettable.logger.debug(f"Data Generator value : {execute}")
    Variable_not_resettable.logger.info(f"Data Generator value : {execute}")

    holidays_file_path = os.path.join(Common_path.input_document,"Holidays.csv") #'Files/Input_Documents/Holidays.csv'

    if os.path.exists(holidays_file_path):
        holidays_list = []

        # Read the CSV file and load its content into the list
        with open(holidays_file_path, mode='r') as file:
            csv_reader = csv.reader(file)
            holidays_list = [row for row in csv_reader]

        # Extract only the dates from the holidays_list
        holiday_dates = [row[0] for row in holidays_list[1:]]  # Skip the header row
        Common_object.holidays = holiday_dates
    if 'EXECUTE:DATE:HOLIDAYEXCLUDED:FORMAT' in execute:
        return dateClass(execute).executeholiday_excludeDate()
    elif 'EXECUTE:DATE:HOLIDAYEXCLUDED:SAVEDATA:FORMAT' in execute:
        return dateClass(execute).executeholiday_excludeDate_and_save_data()
    elif 'EXECUTE:DATE:SATURDAYSUNDAY+:FORMAT' in execute or 'EXECUTE:DATE:SATURDAYSUNDAY-:FORMAT' in execute:
        return dateClass(execute).executesatsun_includeDate()
    elif 'EXECUTE:DATE:FORMAT' in execute:
        return dateClass(execute).executeDate()
    elif 'EXECUTE:TIME:FORMAT' in execute:
        return timeClass(execute).executeTime()
    elif 'EXECUTE:DATETIME:FORMAT' in execute:
        return datetimeClass(execute).executeDatetime()
    elif 'EXECUTE:MONTH:FORMAT' in execute:
        return monthClass(execute).executeMonth()
    elif 'EXECUTE:FY:FORMAT' in execute:
        return financialYearClass(execute).executeFinancialYear()
    elif 'EXECUTE:RAND:FORMAT' in execute:
        properties = re.findall(r'{(.*?)}', execute)[0].split(',')
        if len(properties) > 1:
            return randomClass(execute).executeRandom()
        else:
            if "ALPHA_" in properties[0]:
                return randomClass(execute).randomAlpha()
            elif "ALPHANUM_" in properties[0]:
                return randomClass(execute).randomAlphaNum()
            elif "NUM" in properties[0]:
                return randomClass(execute).randomNum()
    elif 'EXECUTE:DATE:WEEKDAY-' in execute or 'EXECUTE:DATE:WEEKDAY+' in execute:
        return dateClass(execute).weekday()
    elif 'EXECUTE:DATE:PUBLICHOLIDAYINCLUDED' in execute:
        return dateClass(execute).publicholidayIncluded()
    elif 'EXECUTE:DATE:WORKINGDAY' in execute:
        return dateClass(execute).workingday()
    elif 'EXECUTE:DATE:HOLIDAY' in execute:
        return dateClass(execute).holiday()
    elif 'EXECUTE:DATE:WORKDAY-EXCLUDE-WEEKENDS-AND-RAMCO-HOLIDAY' in execute:
        return dateClass(execute).execute_working_weekends_ramco_holiday_exclude()
    elif 'EXECUTE:DATE:WORKDAY'in execute:
        return dateClass(execute).calculate_working_date()