import pandas as pd
df = pd.read_json(r"D:\pandas\json_ex.json")
print(df)
print()

# df.loc[row_idx , col_name] = new_val
df.loc[2 , "name"] = "Hardik Pandya" 
print(df)

# update col
df["salary"] = df["salary"] * 1.20
# 20% increase  
print(df)   