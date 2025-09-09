import pathlib
import time
from kuksa_client.grpc import VSSClient, Datapoint
import random

random_color = [
    0xff0000, 0x0000ff, 0x00ff00,
    0xffff00, 0x00ffff, 0xff00ff, 0xf0fff0,
    0xffffff,
    0xfff000, 0x00f0ff, 0xf0ff00, 0x00fff0, 0xff00f0
]

with VSSClient(
    "localhost",
    55555,
    root_certificates=pathlib.Path("/home/dev/token/CA.pem"),
    token=pathlib.Path("/home/dev/token/provide-all.token")
    .expanduser()
    .read_text(encoding="utf-8")
    .rstrip("\n"),
) as client:
    while True:
        color = random.choice(random_color)
        hex_color = f"#{color:06X}"  # format as #RRGGBB

        client.set_current_values({
            "Vehicle.Cabin.Light.AmbientLight.Row1.DriverSide.IsLightOn": Datapoint(True),
            "Vehicle.Cabin.Light.AmbientLight.Row1.DriverSide.Intensity": Datapoint(50),
            "Vehicle.Cabin.Light.AmbientLight.Row1.DriverSide.Color": Datapoint(hex_color),
        })

        print(f"Set color to {hex_color}")
        time.sleep(1)
