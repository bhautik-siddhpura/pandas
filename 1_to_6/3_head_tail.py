
import pandas as pd
df = pd.read_json(r"D:\pandas\json_ex.json")
print(df.head(8))
print()

df = pd.read_json(r"D:\pandas\json_ex.json")
print(df.tail(4))