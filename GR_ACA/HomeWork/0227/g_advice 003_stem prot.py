# %%
import pandas as pd
import matplotlib.pyplot as plt

# 1. 한글 폰트 및 마이너스 기호 깨짐 설정
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

# 2. 데이터 불러오기 (인코딩 자동 감지 로직)
path = r'C:\Users\jwjun\Desktop\GREEN\노인요양시설_cp949.csv'

try:
    df = pd.read_csv(path, encoding='cp949')
    print("✅ cp949 인코딩으로 읽기 성공")
except UnicodeDecodeError:
    df = pd.read_csv(path, encoding='utf-8')
    print("✅ utf-8 인코딩으로 읽기 성공")

# 3. 데이터 구조 변환 (가로로 된 날짜를 세로 행으로 변경)
# '년월'을 인덱스로 잡고 전치(T)시킨 뒤 날짜 형식으로 변환합니다.
df_clean = df.set_index('년월').T
df_clean.index = pd.to_datetime(df_clean.index)

# 4. 스템 플롯 시각화
plt.figure(figsize=(16, 7)) # 2K 해상도에 맞춰 넉넉하게 설정

# 최신 Matplotlib 버전 환경에 맞춰 use_line_collection 옵션을 제거했습니다.
markerline, stemlines, baseline = plt.stem(df_clean.index, df_clean['요양원 신고 수'])

# 5. 그래프 디자인 디테일 설정
plt.setp(stemlines, 'color', '#E53935', 'linewidth', 3)   # 세로선: 진한 빨강, 두껍게
plt.setp(markerline, 'markerfacecolor', '#E53935', 'markersize', 12) # 끝점: 강조
plt.setp(baseline, 'color', '#757575', 'linewidth', 1)    # 바닥선: 회색

# 6. 축 설정 및 꾸미기
plt.title('노인요양시설 신고 발생 시점 분석 (Stem Plot)', fontsize=20, pad=25)
plt.xlabel('조사 기간 (연도-월)', fontsize=14)
plt.ylabel('신고 건수', fontsize=14)

# 모든 날짜가 잘 보이도록 X축 눈금을 조정하고 45도 회전시킵니다.
plt.xticks(df_clean.index, rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.4)

plt.tight_layout()
plt.show()

print("🏁 2019-03 지점에 솟아오른 라인을 확인하세요!")
# %%