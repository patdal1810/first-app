# Prediction of House Price
# Prediction = 500k
# Actual Price = 300k
# Model is wrong = ~ must adjust

# LOSS FUNCTION
# Story Telling
# Slope
# Derivative
# How Model Learn Step by Step
# Gradient Descent


error = 100
learning_rate = 0.1

for step in range(10):
    error = error - learning_rate * error
    print(error)
