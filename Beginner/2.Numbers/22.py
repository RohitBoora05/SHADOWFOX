r = 84.0

def area(r):
    return int(3.14 * r * r)

pond_area = area(r)
print(pond_area)

def water(area_value):
    return int(area_value * 1.4)

total_water = water(pond_area)
print(total_water)
