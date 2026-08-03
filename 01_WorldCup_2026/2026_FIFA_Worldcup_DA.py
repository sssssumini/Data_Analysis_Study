'''
https://www.kaggle.com/datasets/divyamasha/fifa-world-cup-2026-complete-match-statistics
{ 
    데이터 컬럼 요약
    
    'Match_ID': 경기 인덱스,
    'Date': 경기 날짜,
    'Stage': 경기 단계 (예: 조별리그, 16강, 8강 등),
    'Home_Team': 홈 팀,
    'Away_Team': 어웨이팀,
    'Home_Goals': 득점(H),
    'Away_Goals': 득점(A),
    'Winner': 승자,
    'Possession_Home': 점유율(H),
    'Possession_Away': 점유율(A),
    'Shots_Home': 슈팅 수(H),
    'Shots_Away': 슈팅 수(A),
    'Shots_On_Target_Home': 유효슈팅 수(H),
    'Shots_On_Target_Away': 유효슈팅 수(A),
    'Passes_Home': 패스 수(H),
    'Passes_Away': 패스 수(A),
    'Pass_Accuracy_Home': 패스성공률(H),
    'Pass_Accuracy_Away': 패스성공률(A),
    'Offsides_Home': 오프사이드 수(H),
    'Offsides_Away': 오프사이드 수(A),
    'Corners_Home': 코너킥 수(H),
    'Corners_Away': 코너킥 수(A),
    'Fouls_Home': 파울 수(H),
    'Fouls_Away': 파울 수(A),
    'Yellow_cards_Home': 옐로카드 수(H),
    'Yellow_cards_Away': 옐로카드 수(A),
    'Red_cards_Home': 레드카드 수(H),
    'Red_cards_Away': 레드카드 수(A),
    'Stadium': 경기장
   }

}
'''

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

file_name = '/Users/SUMIN 0207/Documents/SUMIN/2026/Data_Analysis_Study/01_WorldCup_2026/2026_FIFA_Worldcup.csv'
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
win_count = worldcup["Winner"].value_counts()

print(win_count)

# 홈/어웨이 승률 비교 >> 우세한 팀이 어딘지 확인 

Home_Winner = len(worldcup[worldcup["Winner"] == worldcup["Home_Team"]])
Away_Winner = len(worldcup[worldcup["Winner"] == worldcup["Away_Team"]])

if (Home_Winner/matches_num) > (Away_Winner/matches_num) :
    print(f"홈팀의 승률은 {round((Home_Winner/matches_num)*100, 2)}%로 어웨이 팀보다 {round(((Home_Winner/matches_num)-(Away_Winner/matches_num))*100,2)}% 우세합니다.")
else:
    print(f"어웨이팀의 승률은 {round((Away_Winner/matches_num)*100, 2)}%로 홈 팀보다 {round(((Away_Winner/matches_num)-(Home_Winner/matches_num))*100,2)}% 우세합니다.")

# stage 별로 경기 평균 골수 확인하기 >> 그래프 

# x축 >> stage 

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

print(stage_goal_avg)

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

# 어떤 경기 지표가 승패에 가장 큰 영향을 미칠까?




# yellow(0.5) red(1)로 점수를 매겨서 승률 변화 >>

Foul_Index_Home = worldcup["Yellow_cards_Home"] + worldcup["Red_cards_Home"]
Foul_Index_Away = worldcup["Yellow_cards_Away"] + worldcup["Red_cards_Away"]

print(Foul_Index_Away, Foul_Index_Home)


# 


# 출전 국가 중에 가장 오래 못나온 국가 확인 >> 새로운 데이터셋 확인 