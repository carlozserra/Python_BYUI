def main():
    f_odometer = float(input("Enter the first odometer reading (miles): "))
    s_odometer = float(input("Enter the second odometer reading (miles): ")) 
    amount_of_fuel = float(input("Enter the amount of fuel used (gallons): "))

    mpg = miles_per_gallon(f_odometer, s_odometer, amount_of_fuel)

    lp100k = lpk100_from_mpg (mpg)


    print(f"{mpg:.1f} miles per gallon")
    print(f"{lp100k:.2f} liters per 100 kilometers")


def miles_per_gallon (f_odomter, s_odometer, amount_of_fuel):
    mpg = abs(s_odometer - f_odomter) / amount_of_fuel
    return mpg


def lpk100_from_mpg (mpg):
    lp100k = 235.215 / mpg
    return lp100k


main()