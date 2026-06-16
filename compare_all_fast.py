from stable_baselines3 import DQN
from sumo_env import SumoEnv
from fixed_time import run_fixed
import traci

print("\n========== FAST EXPERIMENT MODE ==========\n")

model = DQN.load("dqn_traffic_model")

scenarios = [
    "low.sumocfg",
    "medium.sumocfg",
    "high.sumocfg"
]

for scenario in scenarios:

    print("\n------------------------------------")
    print("Running Scenario:", scenario)
    print("------------------------------------")

    # Fixed-Time
    fixed_wait = run_fixed(scenario)
    print("Fixed-Time Waiting Time:", fixed_wait)

    # RL
    env = SumoEnv(scenario)
    state, _ = env.reset()

    rl_wait = 0
    done = False

    while not done:
        action, _ = model.predict(state, deterministic=True)
        state, reward, done, _, _ = env.step(action)
        rl_wait += -reward

    if traci.isLoaded():
        traci.close()

    print("RL Waiting Time:", rl_wait)

    improvement = ((fixed_wait - rl_wait) / fixed_wait) * 100
    print("Improvement: {:.2f}%".format(improvement))

print("\n=========== EXPERIMENT COMPLETE ===========")