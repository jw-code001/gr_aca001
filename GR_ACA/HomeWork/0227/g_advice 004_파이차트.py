# %%
import pandas as pd
import matplotlib.pyplot as plt

# 1. 한글 폰트 설정
plt.rcParams['font.family'] = 'Malgun Gothic'

# 2. 데이터 불러오기
path = r'C:\Users\jwjun\Desktop\GREEN\노인요양시설_cp949.csv'
try:
    df = pd.read_csv(path, encoding='cp949')
except:
    df = pd.read_csv(path, encoding='utf-8')

# 3. 데이터 요약
df_clean = df.set_index('년월').T
total_months = len(df_clean)
active_months = len(df_clean[df_clean['요양원 신고 수'] > 0])
empty_months = total_months - active_months

# 4. 파이 차트 데이터 설정
labels = [f'신고 발생 ({active_months}개월)', f'데이터 없음 ({empty_months}개월)']
sizes = [active_months, empty_months]
colors = ['#FF7043', '#E0E0E0'] # 강조색과 무채색 대비
explode = (0.2, 0) # 발생 지점만 툭 튀어나오게 설정

# 5. 그리기
plt.figure(figsize=(8, 8))
plt.pie(sizes, explode=explode, labels=labels, autopct='%1.1f%%',
        shadow=True, startangle=140, colors=colors, textprops={'fontsize': 14})

plt.title('전체 조사 기간 대비 신고 데이터 존재 비중', fontsize=18, pad=20)
plt.show()
# %%