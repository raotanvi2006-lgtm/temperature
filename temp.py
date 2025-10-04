temp = int(input("enter the temp(int c):"))
if(temp>48):
    print("hot")
elif(temp<0):
    print("cold")
else:
    print("normal")

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

# Get user input
try:
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = celsius_to_fahrenheit(celsius)
    print(f"🌡️ {celsius:.2f}°C is equal to {fahrenheit:.2f}°F")
except ValueError:
    print("Invalid input. Please enter a numeric value.")
