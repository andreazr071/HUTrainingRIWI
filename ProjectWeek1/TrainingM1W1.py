name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")

print("Hello", name)

if age >= 18:
    print("You are an adult.")
    status = "adult"
else:
    print("You are a minor.")
    status = "minor"

print(name, "is from", city)
