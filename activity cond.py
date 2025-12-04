weather = input("How's the weather today? (sunny/rainy/snowy): ").lower()
hello = input("Enter your name: ")
print(f"Hello, {hello}! Have a great day regardless of the weather!")

if weather == "sunny":
    print(f"{hello}, enjoy the sunshine!") 
elif weather == "rainy":
    print(f"{hello}, hope you stay dry!")
elif weather == "snowy":
    print(f"{hello}, stay cozy out there!")
else:
    print(f"{hello}, I hope you have a wonderful day!")