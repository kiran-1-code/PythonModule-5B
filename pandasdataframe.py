import pandas as pd

student_data1 = {
    'student_id': [1, 2, 3],
    'name': ['Kiran', 'Arun', 'Rahul'],
    'marks': [85, 90, 78]
}

student_data2 = {
    'student_id': [4, 5, 6],
    'name': ['Priya', 'Divya', 'Sneha'],
    'marks': [88, 92, 80]
}

df1 = pd.DataFrame(student_data1)
df2 = pd.DataFrame(student_data2)

result = pd.concat([df1, df2], axis=0, ignore_index=True)

print(result)