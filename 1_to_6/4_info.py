import pandas as pd

# if data frech from file
df = pd.read_json(r"D:\pandas\json_ex.json")
print(df.info())


# if data seted manually
# data = {
#     "name" : ["om","shiv","ram"],
#     "age" : [21,45,62],
#     "state" : ["GJ" , "RJ" , "HR"]
# }
# df = pd.DataFrame(data)
# print(df.info())