
# This project is long, however the difficulty and knowledge requiered is low.
# Units converter. This project have comments that will make you understand every block of code!

# Function to get a numeric value from the user
def get_number(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("Invalid input: please enter a numeric value.")
        return None


def main():
    # Asks the user for the type of conversion
    converter = input("What function of the converter would you want to use: Currency, Length, Temperature, Weight or Time ").lower()

    # CURRENCY
    if converter == "currency":
        currency_convert = input("To what currency would you like to convert euros: Dollars, Yen, Pounds, Francs or Yuans ").lower()

        conversionseu = {
            "dollars": euros_to_dollars,
            "yen": euros_to_yens,
            "pounds": euros_to_pounds,
            "francs": euros_to_francs,
            "yuans": euros_to_yuan
        }

        if currency_convert in conversionseu:
            euros = get_number("How many euros would you like to convert? ")

            if euros is not None:
                result = conversionseu[currency_convert](euros)
                print(round(result, 2))
        else:
            print("Invalid option.")

    # LENGTH
    elif converter == "length":
        length_convert = input("What conversion would you like: Feet, Centimeters, Inches, Kilometers or Miles? ").lower()

        conversionslength = {
            "feet": meters_to_feet,
            "centimeters": meters_to_centimeters,
            "inches": centimeters_to_inches,
            "kilometers": meters_to_kilometers,
            "miles": kilometers_to_miles
        }

        if length_convert in conversionslength:
            value = get_number("Enter the value in the corresponding starting unit: ")

            if value is not None:
                result = conversionslength[length_convert](value)
                print(round(result, 2))
        else:
            print("Invalid option.")

    # TEMPERATURE
    elif converter == "temperature":
        temperature_convert = input("What conversion would you like: Fahrenheit, Kelvin or Celsius? ").lower()

        conversionstemp = {
            "fahrenheit": celsius_to_fahrenheit,
            "kelvin": celsius_to_kelvin,
            "celsius": fahrenheit_to_celsius,
        }

        if temperature_convert == "kelvin":
            value = get_number("Enter the temperature in Celsius: ")

            if value is not None:
                result = conversionstemp["kelvin"](value)
                print(round(result, 2))

        elif temperature_convert == "fahrenheit":
            value = get_number("Enter the temperature in Celsius: ")

            if value is not None:
                result = conversionstemp["fahrenheit"](value)
                print(round(result, 2))

        elif temperature_convert == "celsius":
            direction = input("Convert from Fahrenheit or Kelvin? ").lower()

            if direction == "fahrenheit":
                value = get_number("Enter the temperature in Fahrenheit: ")

                if value is not None:
                    result = conversionstemp["celsius"](value)
                    print(round(result, 2))

            elif direction == "kelvin":
                value = get_number("Enter the temperature in Kelvin: ")

                if value is not None:
                    result = kelvin_to_celsius(value)
                    print(round(result, 2))
            else:
                print("Invalid option.")
        else:
            print("Invalid option.")

    # WEIGHT
    elif converter == "weight":
        weight_convert = input("What conversion would you like: Pounds, Ounces, Kilograms or Grams? ").lower()

        conversionsweight = {
            "pounds": kilograms_to_pounds,
            "ounces": kilograms_to_ounces,
            "kilograms": pounds_to_kilograms,
            "grams": ounces_to_grams
        }

        if weight_convert in conversionsweight:
            if weight_convert == "pounds" or weight_convert == "ounces":
                prompt = "Enter the weight in kilograms: "
            elif weight_convert == "kilograms":
                prompt = "Enter the weight in pounds: "
            else:
                prompt = "Enter the weight in ounces: "

            value = get_number(prompt)

            if value is not None:
                result = conversionsweight[weight_convert](value)
                print(round(result, 2))
        else:
            print("Invalid option.")

    # TIME
    elif converter == "time":
        time_convert = input("What conversion would you like: Minutes, Hours, Days or Weeks? ").lower()

        conversionstime = {
            "minutes": seconds_to_minutes,
            "hours": seconds_to_hours,
            "days": hours_to_days,
            "weeks": days_to_weeks
        }

        if time_convert in conversionstime:
            if time_convert == "minutes" or time_convert == "hours":
                prompt = "Enter the time in seconds: "
            elif time_convert == "days":
                prompt = "Enter the time in hours: "
            else:
                prompt = "Enter the time in days: "

            value = get_number(prompt)

            if value is not None:
                result = conversionstime[time_convert](value)
                print(round(result, 2))
        else:
            print("Invalid option.")

    else:
        print("Invalid option.")


# This block defines the conversion rates of each function of each type of conversion.

# CURRENCY

def euros_to_dollars(euros):
    return float(euros * 1.08)

def euros_to_yens(euros):
    return float(euros * 157.50)

def euros_to_pounds(euros):
    return float(euros * 0.85)

def euros_to_francs(euros):
    return float(euros * 0.93)

def euros_to_yuan(euros):
    return float(euros * 7.85)


# LENGTH

def meters_to_feet(meters):
    return float(meters * 3.28084)

def meters_to_centimeters(meters):
    return float(meters * 100)

def centimeters_to_inches(centimeters):
    return float(centimeters * 0.393701)

def meters_to_kilometers(meters):
    return float(meters / 1000)

def kilometers_to_miles(kilometers):
    return float(kilometers * 0.621371)


# TEMPERATURE

def celsius_to_fahrenheit(celsius):
    return float(celsius * (9/5) + 32)

def celsius_to_kelvin(celsius):
    return float(celsius + 273.15)

def fahrenheit_to_celsius(fahrenheit):
    return float((fahrenheit - 32) * 5/9)

def fahrenheit_to_kelvin(fahrenheit):
    return float((fahrenheit + 459.67) * 5/9)

def kelvin_to_celsius(kelvin):
    return float(kelvin - 273.15)


# WEIGHT

def kilograms_to_pounds(kilograms):
    return float(kilograms * 2.20462)

def kilograms_to_ounces(kilograms):
    return float(kilograms * 35.274)

def pounds_to_kilograms(pounds):
    return float(pounds / 2.20462)

def ounces_to_grams(ounces):
    return float(ounces * 28.3495)

def grams_to_kilograms(grams):
    return float(grams / 1000)


# TIME

def seconds_to_minutes(seconds):
    return float(seconds / 60)

def seconds_to_hours(seconds):
    return float(seconds / 3600)

def minutes_to_hours(minutes):
    return float(minutes / 60)

def hours_to_days(hours):
    return float(hours / 24)

def days_to_weeks(days):
    return float(days / 7)


if __name__ == "__main__":
    main()
