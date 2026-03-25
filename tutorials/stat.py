import numpy as np
from statistics import mode
import matplotlib.pyplot as plt

# 0.86 = 86% chance


# MEAN ((add_total_num) / list_count)
m = [10, 20, 30, 40, 50]
data = np.array([10, 20, 30, 40, 50])
print("Mean", np.mean(data))

# MEADIAN 
data = [10, 12, 15, 200, 13]
print("Median:", np.median(data))

# MODE
data = [1,1,2, 2, 2, 2,3,3,3]
print("Mode: ", mode(data))

# Variance & SD
data = [10, 20, 30, 40, 50]
print("Variance: ", np.var(data))

# Stardard Deviation (Important)
print("STD Dev: ", np.std(data))

# Data Distribution
data = np.random.normal(0, 1, 1000)
plt.hist(data, bins=30)
plt.title("Normal Distribution")
#plt.show()


# Prob = chance something happens
# 0 ~ impossible
# 1 ~ certain

# Spam probability = 0.9

spam_prob = 0.1

if spam_prob > 0.5:
    print("It's Spam email!!!!")
else:
    print("Not Spam email!")

# Conditional Probablility
f_trans = 40
l_trans = 300

print("Fraud probability: ", f_trans/l_trans)








