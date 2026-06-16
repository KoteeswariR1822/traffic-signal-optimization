import matplotlib.pyplot as plt
import numpy as np

# Data from experiment
scenarios = ["Low", "Medium", "High"]

fixed_wait = [20724.0, 1848499.0, 109645.0]
rl_wait = [0.001, 1367.0493, 0.0032]  
# NOTE: replaced 0.0 with 0.001 (log scale cannot show zero)

improvement = [100.0, 99.93, 100.0]

x = np.arange(len(scenarios))
width = 0.35

# =========================
# Graph 1: Waiting Time
# =========================
plt.figure(figsize=(8,5))

bars1 = plt.bar(x - width/2, fixed_wait, width, label="Fixed-Time")
bars2 = plt.bar(x + width/2, rl_wait, width, label="RL (DQN)")

plt.yscale("log")   # 🔥 Important fix

plt.xlabel("Traffic Scenario")
plt.ylabel("Total Waiting Time (Log Scale)")
plt.title("Fixed-Time vs RL Waiting Time Comparison")
plt.xticks(x, scenarios)
plt.legend()

# Add value labels
for bar in bars1:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval, f"{yval:.0f}",
             ha='center', va='bottom', fontsize=8)

for bar in bars2:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval, f"{yval:.2f}",
             ha='center', va='bottom', fontsize=8)

plt.tight_layout()
plt.savefig("waiting_time_comparison.png", dpi=300)
plt.show()


# =========================
# Graph 2: Improvement %
# =========================
plt.figure(figsize=(8,5))

bars = plt.bar(scenarios, improvement)

plt.xlabel("Traffic Scenario")
plt.ylabel("Improvement (%)")
plt.title("Percentage Improvement of RL over Fixed-Time")
plt.ylim(0, 110)

# Add labels
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval,
             f"{yval:.2f}%",
             ha='center', va='bottom')

plt.tight_layout()
plt.savefig("improvement_percentage.png", dpi=300)
plt.show()