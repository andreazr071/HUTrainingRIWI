#12Gym


low = 0
medium = 0
high = 0

for item in range(5):
    name = input("Name: ")
    days = int(input("How many days have you attend the gym this week: "))
    minutes = int(input("Average minutes per day: "))

    if days < 3:
        print("name", "has a low commitment")
        low = low + 1
    elif days <= 4 :
        print(name, "has a medium commitment")
        medium = medium + 1
    else:
       print(name, "has a high commitment")
       high = high + 1

print("Final results:")
print("Low commitment:", low) 
print("Medium commitment:", medium)
print("High commitment:", high) 
       
        
    