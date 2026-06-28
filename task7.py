import numpy as np

sales = [1200, 1500, 900, 2000, 1800, 1700, 1600]
print("Total Sales: ", np.sum(sales))
print("Average Sales: ", np.mean(sales))
max_sale = np.max(sales)
min_sale = np.min(sales)
avg_sales = np.mean(sales)
print("Highest Sales Day: ", sales.index(max_sale)+1, "\tMaximum Sale: ", max_sale)
print("Lowest Sales Day: ", sales.index(min_sale)+1, "\tMinimum Sale: ", min_sale)
print("Standard Deviation: ", np.std(sales))
above_avg_days = np.where(sales > avg_sales)[0]+1
print("Days where sales was above average: ", above_avg_days)
