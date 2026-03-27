#10Dance Academy

classes = int(input("How many classes did you attend this month: "))

if classes <= 5 :
    print("Low assistance")
elif classes > 5 <= 8 :
    print("Medium assistance")
#elif classes >= 9 :
    #print("High assistance")
else:
    print("High assistance")
    