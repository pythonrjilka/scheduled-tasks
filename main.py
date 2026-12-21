import os
import pandas as pd
import datetime as dt
import random
import smtplib
##################### Extra Hard Starting Project ######################
MY_EMAIL = os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("MY_PASSWORD")
# 1. Update the birthdays.csv ✅

# 2. Check if today matches a birthday in the birthdays.csv

now = dt.datetime.now()
month = now.month
day = now.day

birthday_data = pd.read_csv('birthdays.csv')
birthday_list = birthday_data.to_dict(orient="records")
print(birthday_list)

for detail in birthday_list:
    if detail["month"] == month and detail["day"] == day:
        # 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME]
        # with the person's actual name from birthdays.csv
        letter_filename_template = "letter_templates/letter_"
        with open(f"{letter_filename_template}{random.randint(1,3)}.txt") as letter_file:
            letter = letter_file.read()
            letter = letter.replace("[NAME]", detail["name"])
            print(letter)
        # 4. Send the letter generated in step 3 to that person's email address.
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=MY_EMAIL, password=MY_PASSWORD)
            connection.sendmail(from_addr=MY_EMAIL,
                                to_addrs=f"{detail['email']}",
                                msg=f"Subject:Happy Birthday\n\n{letter}"
            )



