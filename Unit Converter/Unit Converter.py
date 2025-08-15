def unit_convert(value, from_unit, to_unit):

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    units_to_meters = {
        "meters": 1,
        "kilometers": 1000,
        "miles": 1609.34,
        "feet": 0.3048
    }

    if from_unit not in units_to_meters or to_unit not in units_to_meters:
        return "Invalid Conversion"
    
    value_in_meters = value * units_to_meters[from_unit]

    converted_value = value_in_meters / units_to_meters[to_unit]

    return converted_value
    

    print("this program converts different types of units")
    print("Supported units include mile, kilometer, meters and feet")

value = float(input("Enter the value to convert: "))
from_unit = input("Convert from: ")
to_unit = input("Convert to: ")

result = unit_convert(value, from_unit, to_unit)
print(f"\n Result: {value} {from_unit} = {result} {to_unit}")
