import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

folder = "01_WorldCup_2026"
filename = "2026_FIFA_Worldcup.csv"

file_name = os.path.join(folder, filename)
worldcup = pd.read_csv(file_name)

# print(worldcup.head())

# print(worldcup.info()) # 데이터 요약 정보 확인
# print(worldcup.describe()) # 데이터 통계 요약 확인

# col_names = worldcup.columns
# print(col_names) # 데이터 컬럼명 확인

# # (1) 데이터 전처리 : 결측치 확인하기 
# print(worldcup.isnull().sum()) 

# 실제 축구 경기 데이터이기 때문에 이상값이 존재할 수 없음. 

# (2) 데이터 파악하기 
# EDA (Exploratory Data Analysis) 탐색적 데이터 분석

# 평균 골수 확인 
sum_goals = worldcup["Home_Goals"].sum() + worldcup['Away_Goals'].sum()
worldcup["Total_Goals"] = worldcup["Home_Goals"] + worldcup['Away_Goals']
matches_num = len(worldcup['Match_ID'])
avg_goals = sum_goals/matches_num
print(f"경기 당 평균 골 수 : {avg_goals}")


# winner팀만 보고싶음 
# win_count = worldcup["Winner"].value_counts()

# print(win_count)

# 홈/어웨이 승률 비교 >> 우세한 팀이 어딘지 확인 

print("\n=== 홈/어웨이 승률 비교 ===")

Home_Winner = len(worldcup[worldcup["Winner"] == worldcup["Home_Team"]])
Away_Winner = len(worldcup[worldcup["Winner"] == worldcup["Away_Team"]])

if (Home_Winner/matches_num) > (Away_Winner/matches_num) :
    print(f"홈팀의 승률은 {round((Home_Winner/matches_num)*100, 2)}%로 어웨이 팀보다 {round(((Home_Winner/matches_num)-(Away_Winner/matches_num))*100,2)}% 우세합니다.")
else:
    print(f"어웨이팀의 승률은 {round((Away_Winner/matches_num)*100, 2)}%로 홈 팀보다 {round(((Away_Winner/matches_num)-(Home_Winner/matches_num))*100,2)}% 우세합니다.")

# stage 별로 경기 평균 골수 확인하기 >> 그래프 

# x축 >> stage 
# 3-4위 결정전은 혼자 10골이라 뺏음.. 

stage_order = [
    "Group",
    "Round of 32",
    "Round of 16",
    "Quarter-Finals",
    "Semi-Finals",
    "Final"
]

stage_goal_avg = (
    worldcup.groupby("Stage")["Total_Goals"]
    .mean()
    .round(2)
    .reindex(stage_order)
)

# print(stage_goal_avg)

plt.figure(figsize=(8,5))

plt.bar(
    stage_goal_avg.index,
    stage_goal_avg.values
)

plt.title("Average Goals by World Cup Stage")
plt.xlabel("Stage")
plt.ylabel("Average Goals")

plt.xticks(rotation=45)

plt.show()

# yellow(0.5) red(1)로 점수를 매겨서 승률 변화 
# 홈어웨이 파울 수 비교 
# 가설 : 어웨이의 파울 수가 더 클 것이다. 

print("=== 홈 어웨이 파울 수 비교 ===")

worldcup["Foul_Index_Home"] = worldcup["Yellow_cards_Home"]*0.5 + worldcup["Red_cards_Home"]*1
worldcup["Foul_Index_Away"] = worldcup["Yellow_cards_Away"]*0.5 + worldcup["Red_cards_Away"]*1

if sum(worldcup["Foul_Index_Home"]) / len(worldcup["Foul_Index_Home"]) > sum(worldcup["Foul_Index_Away"]) / len(worldcup["Foul_Index_Away"]) :
    print("홈 팀의 파울 수가 더 많음")
else :
    print("어웨이 팀의 파울 수가 더 많음")

# 가설  : "파울 지수(Foul Index)가 높을수록 승률이 낮을 것이다."
# 승리팀과 패배팀 파울지수 비교 

print("\n=== 승리팀과 패배팀 파울지수 비교 ===")
Winner_Four_Index = []
Loser_Four_Index=[]

for index, row in worldcup.iterrows():
    if row["Winner"] == row["Home_Team"] :
        Winner_Four_Index.append(row["Foul_Index_Home"])
    elif row["Winner"] == "Tye":
        continue
    else :
        Loser_Four_Index.append(row["Foul_Index_Away"]) 
        
# print(Winner_Four_Index, Loser_Four_Index)

Winner_Four_Avg = round(sum(Winner_Four_Index)/len(Winner_Four_Index),2)
Loser_Four_Avg = round(sum(Loser_Four_Index)/len(Loser_Four_Index),2)

if Winner_Four_Avg > Loser_Four_Avg :
    print(f"승리팀 파울 지수 평균 : {Winner_Four_Avg} / 패배팀 파울 지수 평균 : {Loser_Four_Avg} \n승리팀의 파울지수가 더 높습니다.")
else:
    print(f"승리팀 파울 지수 평균 : {Winner_Four_Avg} / 패배팀 파울 지수 평균 : {Loser_Four_Avg} \n패배팀의 파울지수가 더 높습니다.")

# 어떤 경기 지표가 승패에 가장 큰 영향을 미칠까?
# 경기장의 위치(나라), 해발고도에 따라도 영향이 있을까?
# >> 경기장의 위치+해발고도를 정리한 새로운 csv 파일을 만들어야하는가?
