import traci


def run_fixed(config_file):

    traci.start(["sumo", "-c", config_file, "--no-step-log", "true"])

    total_waiting_time = 0
    step = 0
    MAX_STEPS = 2000   # safety limit

    while step < MAX_STEPS:

        traci.simulationStep()

        waiting = sum(
            traci.lane.getWaitingTime(l)
            for l in traci.lane.getIDList()
        )

        total_waiting_time += waiting
        step += 1

        if traci.simulation.getMinExpectedNumber() <= 0:
            break

    traci.close()

    return total_waiting_time