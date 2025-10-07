import pandas as pd
df = pd.read_json(r"D:\pandas\json_ex.json")
print(df)
print()

# single row on requirment
# print(f"salary more than 60k :  \n { df[df["salary"] > 60000] }")
# print()

# more than 1 req.
print(f"salary more than 70k and department is IT :  \n { df[(df["salary"] > 70000) & (df["department"] == "IT")] }") 
print()

# more than 1 req.
print(f"salary more than 70k and department is IT :  \n { df[(df["salary"] > 70000) | (df["department"] == "IT")] }") 
print()
