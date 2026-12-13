high_income = False
good_credit = False
student = False

if high_income and good_credit:
    print("Eligible")
elif high_income or good_credit:
    print("fuck your self")
else:
    print("not Eligible")

if not student:
    print("Eligible")
else:
    print("Not Eligible")

if (high_income or good_credit) and not student:
    print("Eligible")
else:
    print("Not Eligible") 
