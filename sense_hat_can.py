import can
import board
from sense_hat import SenseHat
import time

sense = SenseHat()

# CAN setup
can_interface = 'can0'

def turn_color(color, intensity_byte):
    # Clamp intensity_byte to 0–255 and convert to 0.0–1.0 float
    intensity = max(0, min(intensity_byte, 255)) / 255.0

    r = int(((color >> 16) & 0xFF) * intensity)
    g = int(((color >> 8) & 0xFF) * intensity)
    b = int((color & 0xFF) * intensity)

    return sense.clear((r, g, b))


def main():
    bus = can.interface.Bus(channel=can_interface, interface='socketcan')
    print(f"Listening on CAN interface {can_interface}...")

    while True:
        msg = bus.recv()  # Wait for a CAN message

        if msg is None:
            continue  # Timeout or no message received

        # Debug: print received message
        print(f"Received: ID={hex(msg.arbitration_id)} Data={msg.data.hex()}")

        # Check for ID 0x123 and data pattern
        if msg.arbitration_id == 0x123 and len(msg.data) == 5:
            # msg.data example for on: 01 ff ff ff 00
            if msg.data[0] == 0x01:
                color = (msg.data[1] << 16) | (msg.data[2] << 8) | msg.data[3]
                turn_color(color, msg.data[4])
                print(f"LEDs ON (R={msg.data[1]}, G={msg.data[2]}, B={msg.data[3]})")
            elif msg.data[0] == 0x00:
                # Turn LEDs off
                sense.clear()
                print("LEDs OFF")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sense.clear()
        print("\nExiting and turning LEDs off.")