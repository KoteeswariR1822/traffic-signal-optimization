import traci
from sumo_env import SumoEnv
from stable_baselines3 import DQN

model = DQN.load("dqn_traffic_model")

env = SumoEnv("medium.sumocfg")

state, _ = env.reset()

total_waiting_time = 0
done = False

while not done:
    action, _ = model.predict(state, deterministic=True)
    state, reward, done, _, _ = env.step(action)
    total_waiting_time += -reward

# Safe close
if traci.isLoaded():
    traci.close()

print("RL Total Waiting Time:", total_waiting_time)