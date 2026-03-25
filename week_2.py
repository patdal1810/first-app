# Conditional Statement.

# score = int(input('Input your score to know your grade: '))
# if score >= 90:
    # print("You are a A student ✅✅✅")
# elif score >= 70:
    # print('You are a B student ✅')
# else:
    # print('You are a C student.. You may need to do better 😌')


# Logica Operators (AND, OR, NOT)
# a, b, c = True, False, True

# if a and b:
    #print("Both a and b are FALSE")

# if b or c:
    # print("One must be True")

# if not b:
    # print("True")


# Real Life Example

# AND
has_username = True
has_password = False

if has_username and has_password:
    print('Login Successful! Welcome!!!')
else:
    print('Missing username or password')

# OR
is_student = False
is_senior = False

if is_student or is_senior:
    print("You get the discounted student price")
else:
    print("The regular price applies")

# NOT
game_over = True

if not game_over:
    print("Keep playing")
else:
    print("Game Over, please try again!!!")


# Combine
is_sunny = True
is_raining = True

if is_sunny and not is_raining:
    print("It is a perfect weather for football game")
else:
    print('IT is not a good weather for football!')



# float for both whole and decima numbers
principal = float(input("Enter loan amount: "))
rate = float(input("Enter interest rate (%): "))
time = float(input("Enter time (years): "))

# Simple Interest Formula
interest = (principal * rate * time) / 100
total_amount = principal + interest

print("Interest:", interest)
print("Total amount to repay:", total_amount)



























