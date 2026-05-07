data = []

with open("lifeexpectancy", 'r') as file:
    next(file)  
    for line in file:
        entity, code, year, life_expectancy = line.strip().split(',')
        data.append((entity, code, int(year), float(life_expectancy)))

min_life_expectancy = min(data, key=lambda x: x[3])
print(f"The year and entity with the lowest life expectancy: Year {min_life_expectancy[2]}, Entity {min_life_expectancy[0]}, Life Expectancy {min_life_expectancy[3]} years")

max_life_expectancy = max(data, key=lambda x: x[3])
print(f"The year and entity with the highest life expectancy: Year {max_life_expectancy[2]}, Entity {max_life_expectancy[0]}, Life Expectancy {max_life_expectancy[3]} years")

year = int(input("Enter a year: "))

year_data = [x for x in data if x[2] == year]


if year_data:
    average_expectancy = sum(x[3] for x in year_data) / len(year_data)
    min_country = min(year_data, key=lambda x: x[3])[0]
    max_country = max(year_data, key=lambda x: x[3])[0]
    print(f"Average life expectancy for {year}: {average_expectancy:.2f} years")
    print(f"Entity with the minimum life expectancy: {min_country}")
    print(f"Entity with the maximum life expectancy: {max_country}")
else:
    print(f" No data available for the year {year}")
