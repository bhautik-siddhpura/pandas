import pandas as pd
df = pd.read_json(r"D:\pandas\json_ex.json")
print("normal data from file :")
print(df)
print()

print("data by describe mrthod :")
print(df.describe())

"""
count --> no. of items
mean --> avg
std (standard deviation) --> 1. small (19,20,21,23,24)
                             2. large (20,26,29,34,39)  
min --> minimum
25% --> quater_1 (20,21,24,26,38,45,60,75) --> 20,21
50% --> quater_2 (20,21,24,26,38,45,60,75) --> 24,26
75% --> quater_3 (20,21,24,26,38,45,60,75) --> 38,45
max% --> quater_4 (20,21,24,26,38,45,60,75) --> 60,75

"""

