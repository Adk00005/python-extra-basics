a = (input("Enter any value between 5 and 9: "))

if (a == "quit"):
    print("Thankyou")

elif (int(a)<5 or int(a)>9):
    raise ValueError("The given value is invalid ")
print("Thankyou\nHave a great Day")
