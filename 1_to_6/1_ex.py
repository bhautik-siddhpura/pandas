import pandas as pd
df = pd.read_csv(r"D:\data_storage\ex_csv.txt" ) 
print(df)
print()

df = pd.read_excel(r"D:\data_storage\excel_ex.xlsx", engine="openpyxl")
print(df)
print()

df = pd.read_json(r"D:\pandas\json_ex.json")
print(df)

# read from online cloude plateform
# gcsfs --> liberary