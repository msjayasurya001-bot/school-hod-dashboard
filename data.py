
import pandas as pd
import random
from pathlib import Path

random.seed(42)

names = [
    "Arun", "Karthik", "Vijay", "Ajay", "Surya",
    "Praveen", "Dinesh", "Rahul", "Sanjay", "Bala",
    "Priya", "Divya", "Kavya", "Anitha", "Nithya",
    "Swetha", "Meena", "Harini", "Keerthana", "Deepa",
    "Manoj", "Gokul", "Vignesh", "Naveen", "Ramesh",
    "Abinaya", "Janani", "Pavithra", "Lavanya", "Ramya"
]

data = []

for i in range(1, 251):
    data.append({
        "ID": i,
        "Name": random.choice(names),
        "Department": "Computer Science",
        "Age": random.randint(18, 23),
        "Tamil": random.randint(30, 100),
        "English": random.randint(30, 100),
        "Maths": random.randint(30, 100),
        "Science": random.randint(30, 100),
        "Computer": random.randint(30, 100)
    })

df = pd.DataFrame(data)

file_path = Path(__file__).parent / "students.xlsx"
df.to_excel(file_path, index=False)

print("250 Student Records Created Successfully!")
print(df.head(10))
print("Total Students:", len(df))
