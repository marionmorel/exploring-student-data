# Load libraries
import pandas as pd
import numpy as np
import codecademylib3
import matplotlib.pyplot as plt
import seaborn as sns

# Import data
students = pd.read_csv('students.csv')

# Task 1
print(students.head())

# Task 2
print(students.describe(include='all'))

# Task 3
math_grade_mean = students.math_grade.mean()
print(math_grade_mean)

# Task 4
math_grade_med = students.math_grade.median()
print(math_grade_med)

# Task 5
math_grade_mode = students.math_grade.mode()
print(math_grade_mode)

# Task 6
math_grade_range = students.math_grade.max() - students.math_grade.min()
print(math_grade_range)

# Task 7
math_grade_std = students.math_grade.std()
print(math_grade_std)

# Task 8
math_grade_mad = students.math_grade.mad()
print(math_grade_mad)

# Task 9
sns.histplot(x='math_grade', data=students)

plt.show()
plt.clf()

# Task 10
sns.boxplot(x='math_grade', data=students)

plt.show()
plt.clf()

# Task 11
print(students.Mjob.value_counts())

# Task 12
print(students.Mjob.value_counts(normalize=True))

# Task 13
sns.countplot(x='Mjob', data=students)

plt.show()
plt.clf()

# Task 14
students.Mjob.value_counts().plot.pie()

plt.show()