import traci
import gymnasium as gym
from gymnasium import spaces
import numpy as np


class SumoEnv(gym.Env):

    def __init__(self, config_file):
        super().__init__()
        self.config_file = config_file

        # Two phases (0 and 1)
        self.action_space = spaces.Discrete(2)

        # 4 vehicle counts + 4 waiting times + 1 phase = 9 features
        self.observation_space = spaces.Box(
            low=0,
            high=1000,
            shape=(9,),
            dtype=np.float32
        )

        self.step_count = 0
        self.max_steps = 2000

    def reset(self, seed=None, options=None):
        
        super().reset(seed=seed)

        if traci.isLoaded():
            traci.close()

        traci.start([
            "sumo",
            "-c", self.config_file,
            "--no-step-log", "true",
            "--waiting-time-memory", "1000"
        ])

        self.step_count = 0
        state = self._get_state()

        return state, {}

    def step(self, action):

        tls_id = traci.trafficlight.getIDList()[0]
        traci.trafficlight.setPhase(tls_id, int(action))

        traci.simulationStep()
        self.step_count += 1

        state = self._get_state()

        # Total waiting time
        waiting_time = sum(
            traci.lane.getWaitingTime(l)
            for l in traci.lane.getIDList()
        )

        # ✅ SCALED reward (VERY IMPORTANT FIX)
        reward = -waiting_time / 10000

        done = (
            traci.simulation.getMinExpectedNumber() <= 0
            or self.step_count >= self.max_steps
        )

        return state, reward, done, False, {}

    def _get_state(self):

        lanes = traci.lane.getIDList()[:4]

        # Vehicle counts
        vehicle_counts = [
            traci.lane.getLastStepVehicleNumber(l)
            for l in lanes
        ]

        # Waiting time per lane (scaled)
        waiting_times = [
            traci.lane.getWaitingTime(l) / 100
            for l in lanes
        ]

        phase = traci.trafficlight.getPhase(
            traci.trafficlight.getIDList()[0]
        )

        return np.array(
            vehicle_counts + waiting_times + [phase],
            dtype=np.float32
        )