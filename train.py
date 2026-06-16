from stable_baselines3 import DQN
from stable_baselines3.common.monitor import Monitor
from sumo_env import SumoEnv

# Train on medium scenario
env = SumoEnv("medium.sumocfg")
env = Monitor(env)

model = DQN(
    "MlpPolicy",
    env,
    learning_rate=0.0003,
    buffer_size=50000,
    learning_starts=5000,
    batch_size=64,
    gamma=0.99,
    train_freq=4,
    target_update_interval=1000,
    exploration_fraction=0.3,
    exploration_final_eps=0.05,
    verbose=1
)

print("Training started...")

model.learn(total_timesteps=300000)

model.save("dqn_traffic_model")

print("Training completed and model saved.")