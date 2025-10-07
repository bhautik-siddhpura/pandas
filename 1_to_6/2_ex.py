import pandas as pd
data = {
    "name" : ["om","shiv","ram"],
    "age" : [21,45,62],
    "state" : ["GJ" , "RJ" , "HR"]
}

df = pd.DataFrame(data)
df.to_csv("output_file_ex.csv")
# df.to_csv("output_file_ex.csv" ,index=False)
print(df)
print()

df_1 = pd.DataFrame(data)
df_1.to_excel("output.xlsx")
print(df_1)
print()


df_2 = pd.DataFrame(data)
df_2.to_json("output_file_ex.json")
print(df_2)