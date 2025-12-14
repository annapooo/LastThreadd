age=int(input("what's your age?"))
name=input("what's your name?")
output=f"Hello,{name}, you will be {age+5} in 5 years"
print(output)
try:
    with open("try.txt","w") as file:
        file.write(output)
except Exception as e:
    print("An error occurred:", e)