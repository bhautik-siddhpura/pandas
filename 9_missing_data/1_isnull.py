
# true ===> if missing val 

import pandas as pd

data = [
    {
        "id": 1,
        "name": "Aarav Sharma",
        "age": 25,
        "department": None,
        "salary": 55000,
        "joining_date": "2022-06-15",
        "skills": [None, "Machine Learning"],
        "address": {
            "city": "Mumbai",
            "state": "Maharashtra"
        }
    },
    {
        "id": 2,
        "name": "Ishita Verma",
        "age": None,
        "department": "HR",
        "salary": 48000,
        "joining_date": None,
        "skills": ["Communication", "Onboarding"],
        "address": {
            "city": "Delhi",
            "state": "Delhi"
        }
    },
    {
        "id": 3,
        "name": None,
        "age": 24,
        "department": "Finance",
        "salary": 60000,
        "joining_date": "2023-01-25",
        "skills": ["Accounting", "Budgeting"],
        "address": {
            "city": "Ahmedabad",
            "state": None
        }
    }
]

df = pd.DataFrame(data)
print(df)
print()

print(df.isnull())
print()

print(df.isnull().sum())