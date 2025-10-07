import pandas as pd
df = pd.read_json(r"D:\pandas\json_ex.json")
print(df)
print()

print(f'SHAPE : {df.shape}')
print()

print(f'COLOUMN : {df.columns}')
 