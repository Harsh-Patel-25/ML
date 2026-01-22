import numpy as np
from statistics import mode, median

data = [12, 15, 20, 20, 25, 30, 35, 40, 45, 50]

arr = np.array(data)
mean_value = np.mean(arr)
median_value = np.median(arr)
mode_value = mode(arr)
variance_value = np.var(arr)
std_deviation = np.std(arr)
Q1 = np.percentile(arr, 25)
Q2 = np.percentile(arr, 50)   
Q3 = np.percentile(arr, 75)
IQR = Q3 - Q1

print("Dataset:", arr)
print("Mean:", mean_value)
print("Median:", median_value)
print("Mode:", mode_value)
print("Variance:", variance_value)
print("Standard Deviation:", std_deviation)
print("First Quartile (Q1):", Q1)
print("Second Quartile (Q2):", Q2)
print("Third Quartile (Q3):", Q3)
print("Interquartile Range (IQR):", IQR)