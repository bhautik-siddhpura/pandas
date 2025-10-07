
# to remove col

import pandas as pd
df = pd.read_json(r"D:\pandas\json_ex.json")

print(df)
print()

# df.drop(columns=["joining_date"] , inplace=True)
df.drop(columns=["joining_date" , "age"] , inplace=True)
print(df)