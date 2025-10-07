
import pandas as pd

data = [
    {
        "id": 1,
        "name": "Aarav Sharma",
        "age": 25,
        "department": None,
        "salary": None,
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
    },
    {
        "id": 4,
        "name": "Meera Iyer",
        "age": 26,
        "department": "IT",
        "salary": 72000,
        "joining_date": "2020-08-05",
        "skills": [ "AWS", "Docker"],
        "address": {
            "city": "Pune",
            "state": "Maharashtra"
        }
    },
    {
        "id": 5,
        "name": "Raj Singh",
        "age": 30,
        "department": "Marketing",
        "salary": 50000,
        "joining_date": "2019-03-20",
        "skills": ["SEO","Google Ads"],
        "address": {
            "city": "Jaipur",
            "state": "Rajasthan"
        }
    }
]

df = pd.DataFrame(data)
print(df)
print()

# df.fillna("any_val" ,inplace=True)
# # set any value 
# print(df)
# print() 

# df["age"].fillna(df["age"].mean() , inplace=True)
# print(df)
# work only for num

# df["salary"].fillna(df["salary"].mean() , inplace=True)
# print(df)

# OR -->

df["salary"] = df["salary"].fillna(df["salary"].mean())
print(df)
