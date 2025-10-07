
# interpolation --->  set default value base on given values    

import pandas as pd

data = [
   
    {
        "id": 2,
        "name": "Ishita Verma",
        "age": 26.0,
        "department": "HR",
        "salary": 48000,
      
    },
    {
        "id": 3,
        "name": None,
        "age": 24,
        "department": "Finance",
        "salary": 60000,
       
    },
    {
        "id": 4,
        "name": "Meera Iyer",
        "age": 26,
        "department": "IT",
        "salary": 72000,
       
    },
    {
        "id": 5,
        "name": "Raj Singh",
        "age": 30,
        "department": "Marketing",
        "salary": 50000,
       
    }
]

df = pd.DataFrame(data)
print(df)
print()

gr = df.groupby("age")["salary"].sum()
print(gr)

