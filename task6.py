import numpy as np

marks = np.array([78, 85, 90, 66, 72, 88, 95, 60])

sorted_marks = np.sort(marks)
print("Sorted Array: ", sorted_marks)

p25 = np.percentile(marks, 25)
p50 = np.percentile(marks, 50)
p75 = np.percentile(marks, 75)
print("25 Percentile: ", p25)
print("50 Percentile: ", p50)
print("75 Percentile: ", p75)

mean = np.mean(marks)
above_avg_count = np.sum(marks > mean)
print("Count of students who scored above average: ", above_avg_count)
