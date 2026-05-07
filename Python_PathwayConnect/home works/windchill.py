def calculate_wind_chill(temperature_F, wind_speed_mph):
    wci = 35.74 + 0.6215 * temperature_F - 35.75 * (wind_speed_mph ** 0.16) + 0.4275 * temperature_F * (wind_speed_mph ** 0.16)
    return wci

def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

temperature = float(input("Enter the temperature: "))
temperature_unit = input("Is the temperature in Celsius (C) or Fahrenheit (F)? ").upper()

if temperature_unit == 'C':
    temperature = celsius_to_fahrenheit(temperature)
print(f"Temperature: {temperature:.2f}°F")

print("\nWind Chill Values:")
for wind_speed_mph in range(5, 61, 5):
    wind_chill = calculate_wind_chill(temperature, wind_speed_mph)
    print(f"At {wind_speed_mph} mph: {wind_chill:.2f}°F")
