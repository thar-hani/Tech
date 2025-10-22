# fruits = ("apple", "banana", "cherry", "mango", "banana")
# 1.Determine the length of the fruits tuple.
# print(len(fruits))

# Identify the index of the initial occurrence of "banana".
# print(fruits.index("banana"))


# 3. Attempt to modify "cherry" to "grape"
# Tuple  is unmutable ,so we can't directly modify.

# 4.Transform the tuple into a list, make a modification, and then convert it back to a tuple.
# fruits_list=list(fruits)
# fruits_list[2]="grape"
# fruits=tuple(fruits_list)
# print("Modified tuple:",fruits)


# --------------------------------------------------------------------------------------------------------------------------------------------------

# # Activity 2: Tuples Grouping
# colors = ("red", "green", "blue")
# shapes = ("circle", "square", "triangle")

# 1.Combine colors and shapes to create a new tuple called art.
# print(colors + shapes)

#2. Demonstrate how to repeat a tuple, specifically colors three times.
# art=colors*3
#  print(art)

# 3.Add an art element called “Diamond” to the art tuple.
# print(art + ("Diamond",))


# 4.Extract and print the middle element from the art tuple using slicing.
# middle_index = len(art) // 2
# middle_element = art[middle_index]
# print("Middle element:", middle_element)
# 
# 5. Verify if the string "square" exists within the art tuple.
# exists_square = "square" in art
# print("Is 'square' in art?", exists_square)

# Activity 3: Tuple Operations
# marks = (78, 85, 69, 90, 85)
# 1.Determine the highest and lowest marks.
# highest = max(marks)
# lowest = min(marks)
# print("Highest mark:", highest)
# print("Lowest mark:", lowest)

# # Count the occurrences of the mark 85.
# count_85 = marks.count(85)
# print("Occurrences of 85:", count_85)

# Calculate the average marks using the sum() and len() functions.
# average = sum(marks) / len(marks)
# print("Average marks:", average)


# Activity 4: Rainfall Data:

monthly_rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)
# # Calculate the total annual rainfall.
# total_rainfall = sum(monthly_rainfall)
# print("Total annual rainfall:", total_rainfall)

# # Determine the average rainfall for the year.
# average_rainfall = total_rainfall / len(monthly_rainfall)
# print("Average monthly rainfall:", average_rainfall)

# Identify the month(s) with exactly 120 mm of rainfall. (Hint: Consider using enumerate() or .count().) Print the count of months (Must have) 
# Bonus: If Possible -> Print the names of the months which had 120 mm rainfall (HINT: use a dictionary variable and map it)
# months_120 = [i+1 for i, rain in enumerate(monthly_rainfall) if rain == 120]
# print("Months with 120 mm rainfall:", months_120)

# Find the highest and lowest rainfall values recorded.
# max_rain = max(monthly_rainfall)
# min_rain = min(monthly_rainfall)
# print("Highest rainfall:", max_rain)
# print("Lowest rainfall:", min_rain)