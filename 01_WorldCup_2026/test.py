import pandas as pd

file_name = '/Users/SUMIN 0207/Documents/SUMIN/2026/Data_Analysis_Study/01_WorldCup_2026/2026_FIFA_Worldcup.csv'
worldcup = pd.read_csv(file_name)

print(worldcup.head())
