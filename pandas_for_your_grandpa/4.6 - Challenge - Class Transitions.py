import pandas as pd
import numpy as np

# You have a DataFrame called schedules that represents the daily schedule of each student in a school.
# For example, If Ryan attends four classes - math, english, history, and chemistry,
# your schedules DataFrame will have four rows for Ryan in the order he attends each class.

generator = np.random.default_rng(seed=1234)
classes = ['english', 'math', 'history', 'chemistry', 'gym', 'civics', 'writing', 'engineering']

schedules = pd.DataFrame({
    'student_id': np.repeat(np.arange(100), 4),
    'class': generator.choice(classes, size=400, replace=True)
}).drop_duplicates()
schedules['grade'] = generator.integers(101, size=schedules.shape[0])
print(schedules)

# You have this theory that the sequence of class-to-class transitions affects students' grades.
# For instance, you suspect Ryan would do better in his Chemistry class if it immediately followed his Math class
# instead of his History class.

# Determine the average and median Chemistry grade for groups of students based on the class they have immediately
# prior to Chemistry. Also report how many students fall into each group.

# TEACHER'S SOLUTION
# 1. Insert a new column 'prev_class' that tells the previous class of each student
# The trick here is to group by student_id and then use transform with the Series.shift method
# so that for each student_id the class Series shifts forwards one period
schedules['prev_class'] = schedules.groupby('student_id')['class'].transform(pd.Series.shift)

# 2. Then, group by class and prev_class and aggregate taking the count of student_id, average grade and
# median grade
class_pairs = schedules.groupby(['prev_class', 'class']).agg(
    students=('student_id', 'count'),
    avg_grade=('grade', 'mean'),
    med_grade=('grade', 'median')
)

# 3. Lastly, use the .xs method with key='chemistry', axis=0, level=1, to pick out class pairs that end
# with chemistry and then chain that with .sort_values('med_grade') to make the output a little more
# insightful.
class_pairs.xs(key='chemistry', axis=0, level=1, drop_level=False).sort_values('med_grade')
print(class_pairs.xs(key='chemistry', axis=0, level=1, drop_level=False).sort_values('med_grade'))
#                        students  avg_grade  med_grade
# prev_class  class
# math        chemistry         3  26.000000       23.0
# history     chemistry         3  35.333333       27.0
# english     chemistry         6  32.666667       31.5
# engineering chemistry         6  43.333333       43.5
# writing     chemistry         3  45.333333       46.0
# civics      chemistry         2  55.000000       55.0
# gym         chemistry         2  68.500000       68.5
