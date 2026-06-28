import numpy as np

marks = np.array([78, 85, 90, 66, 72, 88, 95, 60])

mean_val = np.mean(marks)
median_val= np.median(marks)
variance_val=np.var(marks)
std_val = np.std(marks)
min_val = np.min(marks)
max_val = np.max(marks)
range_val = max_val-min_val

print("Mean: ", mean_val)
print("Median: ", median_val)
print("Variance: ", variance_val)
print("Standard Deviation: ", std_val)
print("Minimum Value: ", min_val)
print("Maximum Value: ", max_val)
print("Range: ", range_val)