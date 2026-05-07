# Read data from the file
data = []
filename = "lifeexpectancy"  # Replace with your file's name

with open(filename, 'r') as file:
    for line in file:
        entity, code, year, life_expectancy = line.strip().split(',')
        data.append((entity, code,year,life_expectancy))

# Find the year and country with the lowest life expectancy
min_entity, min_code, min_year, min_expectancy = data[0]

for entity, code, year, expectancy in data:
    if expectancy < min_expectancy:
        min_entity, min_code, min_year, min_expectancy = entity, code, year, expectancy

print(f"The year and country with the lowest life expectancy: Year {min_year}, Country {min_entity}, Code {min_code}, Life Expectancy {min_expectancy}")

# Find the year and country with the highest life expectancy
max_entity, max_code, max_year, max_expectancy = data[0]

for entity, code, year, expectancy in data:
    if expectancy > max_expectancy:
        max_entity, max_code, max_year, max_expectancy = entity, code, year, expectancy

print(f"The year and country with the highest life expectancy: Year {max_year}, Country {max_entity}, Code {max_code}, Life Expectancy {max_expectancy}")

# Allow the user to input a year and find the average life expectancy, as well as the country with min and max life expectancies
year = int(input("Enter a year: "))
year_data = [x for x in data if x[2] == year]

if year_data:
    total_expectancy = 0
    min_entity, max_entity = year_data[0][0], year_data[0][0]
    min_expectancy, max_expectancy = year_data[0][3], year_data[0][3]

    for entity, code, _, expectancy in year_data:
        total_expectancy += expectancy

        if expectancy < min_expectancy:
            min_entity, min_expectancy = entity, expectancy

        if expectancy > max_expectancy:
            max_entity, max_expectancy = entity, expectancy

    average_expectancy = total_expectancy / len(year_data)
    print(f"Average life expectancy for {year}: {average_expectancy}")
    print(f"Country with the minimum life expectancy: {min_entity}")
    print(f"Country with the maximum life expectancy: {max_entity}")
else:
    print(f"No data available for the year {year}")
