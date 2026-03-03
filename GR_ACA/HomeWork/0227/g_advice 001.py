# %%
import pandas as pd
import matplotlib.pyplot as plt

# 1. 한글 폰트 설정 (윈도우 환경 필수)
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

# 2. 데이터 불러오기
path = r'C:\Users\jwjun\Desktop\GREEN\노인요양시설_cp949.csv'
df = pd.read_csv(path, encoding='cp949')

# 3. 데이터 모양 바꾸기 (가로 데이터를 세로로 전환)
# '년월' 행을 컬럼으로 만들고 나머지를 데이터로 변환합니다.
df_melted = df.set_index('년월').T
df_melted.index.name = '날짜'
df_melted.reset_index(inplace=True)

# 4. 날짜 데이터 형식 변환 (그래프에서 시간 순서대로 정렬되게 함)
df_melted['날짜'] = pd.to_datetime(df_melted['날짜'])

# 5. 그래프 그리기
plt.figure(figsize=(15, 7)) # 2K 모니터용 넓은 사이즈

# 요양원 신고 수 꺾은선 그래프
plt.plot(df_melted['날짜'], df_melted['요양원 신고 수'], 
         marker='o', linestyle='-', color='b', label='요양원 신고 수', linewidth=2)

# 새로 지어진 시설 수 막대 그래프
plt.bar(df_melted['날짜'], df_melted['새로 지어진 시설 수'], 
        alpha=0.3, color='orange', label='새로 지어진 시설 수', width=20)

# 그래프 꾸미기
plt.title('노인요양시설 현황 추이 (2017-07 ~ 2019-06)', fontsize=18, pad=20)
plt.xlabel('연도 및 월', fontsize=12)
plt.ylabel('시설 수', fontsize=12)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.show()

print("그래프 출력이 완료되었습니다! 2019년 3월의 급격한 변화를 확인해보세요.")
# %%