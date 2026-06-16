import os

os.system(
    "netgenerate --grid --grid.number=2 "
    "--default.lanenumber=1 "
    "--default.speed=13.9 "
    "--tls.guess=true "
    "--output-file=intersection.net.xml"
)

print("Network generated successfully")