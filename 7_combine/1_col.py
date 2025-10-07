import pandas as pd
df = pd.read_json(r"D:\pandas\json_ex.json")
print(df)
print()

# single col 
print(f"salary of all employees :\n{ df["salary"] }")
print() 

# more than 1 col
print(f"salary and joining_date of all employees :\n{df[["salary" , "joining_date"]]}")
print()
