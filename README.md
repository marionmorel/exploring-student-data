# Exploring Student Data

## Data Scientist: Analytics - Codecademy

Imagine that you work for a school district and have collected some data on local students and their parents. You’ve been tasked with answering some important questions:

* How are students performing in their math classes?
* What do students’ parents do for work?
* How often are students absent from school?

In this project, you’ll explore and summarize some student data in order to answer these questions.

Data citation:

Dua, D. and Graff, C. (2019). UCI Machine Learning Repository [[http://archive.ics.uci.edu/ml]](http://archive.ics.uci.edu/ml). Irvine, CA: University of California, School of Information and Computer Science. [http://archive.ics.uci.edu/ml/datasets/Student+Performance](http://archive.ics.uci.edu/ml/datasets/Student+Performance)

Paulo Cortez, University of Minho, Guimarães, Portugal, [http://www3.dsi.uminho.pt/pcortez](http://www3.dsi.uminho.pt/pcortez)

### Tasks

#### Initial exploration

1. The provided dataframe (saved as students) includes the following variables/features:

* <code>address</code>: the location of the student’s home (<code>'U'</code> for urban and <code>'R'</code> for rural)
* <code>absences</code>: the number of times the student was absent during the school year
* <code>Mjob</code>: the student’s mother’s job industry
* <code>Fjob</code>: the student’s father’s job industry
* <code>math_grade</code>: the student’s final grade in math, ranging from 0 to 20
Use the pandas <code>.head()</code> method to inspect the first few rows of data.

2. Use the pandas <code>.describe()</code> method to print out summary statistics for all five features in the dataset. Inspect the output. Do more students live in urban or rural locations?

#### Summarize a typical student grade

3. Let’s start by trying to summarize the <code>math_grade</code> column. Calculate and print the mean value of <code>math_grade</code>.

4. Next, calculate and print the median value of <code>math_grade</code>. Compare this value to the mean. Is it smaller? larger?

5. Finally, calculate and print the mode of the <code>math_grade</code> column. What is the most common grade earned by students in this dataset? How different is this number from the mean and median?

#### Summarize the spread of student grades

6. Next, let’s summarize the spread of student grades. Calculate and print the range of the <code>math_grade</code> column.

7. Calculate and print the standard deviation of the <code>math_grade</code> column. About two thirds of values fall within one standard deviation of the mean. What does this number tell you about how much math grades vary?

8. Finally, calculate the mean absolute deviation of the <code>math_grade</code> column. This is the mean difference between each students’s score and the average score.

#### Visualize the distribution of student grades

9. Now that we’ve summarized student grades using statistics for central tendency and spread, let’s visualize the distribution using a histogram. Use the seaborn <code>histplot()</code> function to create a histogram of <code>math_grade</code>.

Note that we’ve provided code to show and clear each plot using:
```
plt.show()
plt.clf()
```

This ensures that the plots don’t get layered on top of each other. Make sure that you add your code to call <code>sns.histplot()</code> above <code>plt.show()</code>.

10. Another way to visualize the distribution of a quantitative variable is using a box plot. Use the seaborn <code>boxplot()</code> function to create a boxplot of <code>math_grade</code>.
Make sure to add this code after the first call to <code>plt.clf()</code> from the above plot and before the second call to <code>plt.show()</code>.

#### Summarize mothers' jobs

11. The <code>Mjob</code> column in the dataset contains information about what the students mothers do as a profession. Summarize the <code>Mjob</code> column by printing the number of students who have mothers with each job type.
Which value of <code>Mjob</code> is most common?

12. Now, calculate and print the **proportion** of students who have mothers with each job type. What proportion of students have mothers who work in health?

#### Visualize the distribution of mothers' jobs

13. Now that we’ve used summary statistics to understand the relative frequencies of different mothers’ jobs, let’s visualize the same information with a bar chart. Use the seaborn <code>countplot()</code> function to create a bar chart of the <code>Mjob</code> variable.

14. We can also visualize the same information using a pie chart. Create a pie chart of the <code>Mjob</code> column.

#### Further exploration

15. Congratulations! You’ve begun to explore a dataset by calculating summary statistics and creating some basic data visualizations.
