# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. 그래프 한글 깨짐 방지 설정 (윈도우 맑은 고딕)
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

# 2. 데이터 불러오기 (인코딩 자동 감지 로직)
path = r'C:\Users\jwjun\Desktop\GREEN\노인요양시설_cp949.csv'

try:
    # 먼저 cp949로 시도
    df = pd.read_csv(path, encoding='cp949')
    print("✅ cp949 인코딩으로 파일을 성공적으로 읽었습니다.")
except UnicodeDecodeError:
    # 에러 나면 utf-8로 시도
    df = pd.read_csv(path, encoding='utf-8')
    print("✅ utf-8 인코딩으로 파일을 성공적으로 읽었습니다.")

# 3. 데이터 구조 재편성 (가로 -> 세로)
# '년월'을 인덱스로 잡고 행렬을 바꾼 뒤, 날짜 형식으로 변환합니다.
df_clean = df.set_index('년월').T
df_clean.index = pd.to_datetime(df_clean.index)

# 히트맵을 위해 연도(Year)와 월(Month) 컬럼 추가
df_clean['연도'] = df_clean.index.year
df_clean['월'] = df_clean.index.month

# 4. 시각화 - 히트맵 (어느 시점에 데이터가 집중되었나?)
# '요양원 신고 수' 데이터를 연도/월별 표로 재구성
pivot_table = df_clean.pivot(index='연도', columns='월', values='요양원 신고 수')

plt.figure(figsize=(12, 5))
sns.heatmap(pivot_table, annot=True, cmap="YlGnBu", cbar=True, linewidths=.5)

plt.title('노인요양시설 신고 현황 히트맵 (연도/월별)', fontsize=16, pad=20)
plt.xlabel('월', fontsize=12)
plt.ylabel('연도', fontsize=12)

plt.tight_layout()
plt.show()

# 5. 데이터 확인 출력
print("\n[ 변환된 데이터 하단 5행 확인 ]")
print(df_clean.tail())
# %%