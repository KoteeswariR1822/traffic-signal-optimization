import traci

traci.start(["sumo", "-c", "medium.sumocfg"])

tls_id = traci.trafficlight.getIDList()[0]

print("Traffic Light ID:", tls_id)
print("Phases:")

logic = traci.trafficlight.getAllProgramLogics(tls_id)[0]

for i, phase in enumerate(logic.phases):
    print(f"Phase {i}: {phase.state}")

traci.close()