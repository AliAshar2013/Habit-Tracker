#habits = (habit, total days completed)
habits = (("Reading", 5), ("Coding", 7), ("Exercise", 3))

print("Total habits: ", len(habits))
print("First habit: ", habits[0])
print("Second habit: ", habits[1])
print("Third habit: ", habits[2])

print("Last habit using sicing: habit[::-1]")

coding_index = habits.index(("Coding", 7))
print("The index of the Coding habit is:", coding_index)
"""This will give you an error"""
print(coding_index.__doc__)