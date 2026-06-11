import numpy as np
import matplotlib.pyplot as plt

# Tham số ban đầu
N = 1000
beta = 0.05
gamma = 0.1
I0 = 1
R0 = 0
S0 = N - I0 - R0
dt = 1
T = 160
num_steps = int(T / dt)
num_simulations = 50

# Danh sách lưu kết quả
all_S = []
all_I = []
all_R = []

# Mô phỏng nhiều lần
for sim in range(num_simulations):
    S = [S0]
    I = [I0]
    R = [R0]
    for t in range(num_steps):
        s, i, r = S[-1], I[-1], R[-1]
        p_infect = beta * i / N
        p_recover = gamma

        new_infect = np.random.binomial(s, p_infect * dt)
        new_recover = np.random.binomial(i, p_recover * dt)

        s = max(s - new_infect, 0)
        i = max(i + new_infect - new_recover, 0)
        r = min(r + new_recover, N)

        S.append(s)
        I.append(i)
        R.append(r)

    all_S.append(S)
    all_I.append(I)
    all_R.append(R)

t_range = np.arange(num_steps + 1)

# Vẽ S
plt.figure(figsize=(8, 5))
for S in all_S:
    plt.plot(t_range, S, alpha=0.6)
plt.title('S - Người dễ nhiễm bệnh')
plt.xlabel('Thời gian (ngày)')
plt.ylabel('Số người')
plt.grid(True)
plt.tight_layout()
plt.show()

# Vẽ I
plt.figure(figsize=(8, 5))
for I in all_I:
    plt.plot(t_range, I, alpha=0.6, color='red')
plt.title('I - Người đang nhiễm bệnh')
plt.xlabel('Thời gian (ngày)')
plt.ylabel('Số người')
plt.grid(True)
plt.tight_layout()
plt.show()

# Vẽ R
plt.figure(figsize=(8, 5))
for R in all_R:
    plt.plot(t_range, R, alpha=0.6, color='green')
plt.title('R - Người đã hồi phục')
plt.xlabel('Thời gian (ngày)')
plt.ylabel('Số người')
plt.grid(True)
plt.tight_layout()
plt.show()
