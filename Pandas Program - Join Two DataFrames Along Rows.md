# 🧪 Pandas Program: Join Two DataFrames Along Rows

## 🎯 AIM

To write a Python program using Pandas to **join two DataFrames along rows** (row-wise concatenation) and assign all data to a new DataFrame.

---

## 🧠 ALGORITHM

1. **Import Libraries**: Import the `pandas` library.
2. **Create First DataFrame**: Use a dictionary to create `student_data1`.
3. **Create Second DataFrame**: Use another dictionary to create `student_data2`.
4. **Concatenate DataFrames**: Use `pd.concat()` with `axis=0` to concatenate both DataFrames row-wise.
5. **Display Result**: Print the new combined DataFrame.

---

## 💻 Program

```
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
```

## Output
<img width="300" height="300" alt="pym5q5" src="https://github.com/user-attachments/assets/eb88383f-f6bc-4853-b39f-023e4dc0f1b1" />

## Result
