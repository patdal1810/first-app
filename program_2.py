

# Loops in python (For Loop)
# Print 1 to 100
start = 1
end = 101
# for i in range(start, end):
    #print(i)

# Iterate over a string
name = "Ibrahim"
for c in name:
    if c == 'a':
        print('I am A')
    print(c)

print("\n\n")

# Iterate over list
names_of_student = ['Ibrahim', 'koloh', 'Olarinwaju', 'Patrick']
print(names_of_student)

print("\n\n")
for i in range(len(names_of_student)):
    print(f'{i + 1}. {names_of_student[i]}')


# 1. Ibrahim
# 2. Koloh
