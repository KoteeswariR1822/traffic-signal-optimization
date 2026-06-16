route = """
<routes>
    <vType id="car" accel="1.0" decel="4.5" sigma="0.5" length="5"/>

    <flow id="flow1" type="car"
          begin="0" end="3600"
          number="800"
          from="left" to="right"/>

    <flow id="flow2" type="car"
          begin="0" end="3600"
          number="800"
          from="top" to="bottom"/>
</routes>
"""

with open("medium.rou.xml", "w") as f:
    f.write(route)

print("Route file created successfully")