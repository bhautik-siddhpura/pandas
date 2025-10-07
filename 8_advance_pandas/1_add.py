import pandas as pd
df = pd.read_json(r"D:\pandas\json_ex.json")
print(df)
print()

# add(generate) new data from older data 
# assining()
print("salary of all employees with bonus :")
df["bonus"] = df["salary"] * 0.1
# df["new_salary"] = df["bonus"] + df["salary"]
print(df) 
print()


# for particular loc data add on
# df.insert(loc , "new_col_name" , data)
df.insert(5, "new_salary" , [60500.0 ,52800.0, 66000.0, 79200.0, 55000.0, 71500.0, 51700.0, 88000.0, 57200.0, 49500.0])
print(df)

# same col & raw not add two time 

# 9.00