"""Module 1 practice 2: Road trip planner"""

distance = float(input("Distance in km? "))
speed = float(input("Average speed in km per hour? "))
fuel_per_100 = float(input("Fuel cost for 100 km? "))

# Work in minutes, then split them into hours and what is left over.
total_minutes = round(distance / speed * 60)
hours = total_minutes // 60
minutes = total_minutes % 60

fuel_cost = distance / 100 * fuel_per_100
people = 4

print(f"The trip takes {hours} hours and {minutes} minutes.")
print(f"Fuel costs ${fuel_cost:.2f}, or ${fuel_cost / people:.2f} each for {people} people.")
