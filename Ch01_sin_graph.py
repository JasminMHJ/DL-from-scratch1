import numpy as np
import matplotlib.pyplot as plt

# 아나콘다 연결 확인용 출력
print("NumPy 버전:", np.__version__)

# 간단한 그래프 그려보기
x = np.arange(0, 6, 0.1)
y = np.sin(x)
plt.plot(x, y)
plt.title("M1 Pro Deep Learning Test")
plt.show()