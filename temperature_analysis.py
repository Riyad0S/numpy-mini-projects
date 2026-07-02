import numpy as np

temperatures = np.array([
    [30, 32, 31, 29],
    [35, 36, 34, 33],
    [28, 27, 29, 30],
    [40, 39, 41, 42],
    [25, 26, 24, 23]
])

print(temperatures)
print("--" * 40)

# temperature for city 3
print("City 3's temperature:", temperatures[2, :])
print("--" * 40)

# temperatures for day 2
print("Day 2's temperature:\n", temperatures[:,1:2])
print("--" * 40)

# printing first 3 cites
print("First 3 cites temperatures:\n", temperatures[:3, :])
print("--" * 40)

# printing last 2 cites
print("Last 2 cites temperatures:\n", temperatures[3:, :])
print("--" * 40)

# printing day 3 and day 4 for every city
print("Day 3 and Day 4 temperatures for each city:\n", temperatures[:, 2:])
print("--" * 40)

# printing temperatures above 34
print("Temperatures above or equals 35:\n", temperatures[temperatures >= 35])
print("--" * 40)

# Hottest temperature
print("Hottest temperature:\n", np.max(temperatures))
print("--" * 40)

# Coldest temperature
print("Coldest temperature:\n", np.min(temperatures))
print("--" * 40)

# Average temperature for each city
print("Average temperature for each city:\n", np.mean(temperatures, axis = 1))
print("--" * 40)

# Average temperature for each day
print("Average temperature for each day:\n", np.mean(temperatures, axis = 0))
print("--" * 40)