
import time
import sys
import os

# Add parent directory to path to allow importing mecanum module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    import Board
except ImportError:
    print("Warning: Hiwonder Board module not found. Using Mock.")
    class MockBoard:
        def setMotor(self, port, speed):
            print(f"Board.setMotor(port={port}, speed={speed})")
    Board = MockBoard()

from mecanum import config

def test_single_motor(port, name):
    print(f"Testing {name} (Port {port})...")
    print("  Forward (Speed 50)...")
    Board.setMotor(port, 50)
    time.sleep(1)
    print("  Stop...")
    Board.setMotor(port, 0)
    time.sleep(0.5)
    print("  Reverse (Speed -50)...")
    Board.setMotor(port, -50)
    time.sleep(1)
    print("  Stop...")
    Board.setMotor(port, 0)
    time.sleep(1)

def main():
    print("=== Mecanum Motor Test ===")
    print("This script spins each motor individually to verify wiring.")
    print("Please lift the robot so wheels can spin freely.")
    print("Press Ctrl+C to abort.")
    
    try:
        input("Press Enter to start...")
        
        test_single_motor(config.MOTOR_FL, "Front-Left")
        test_single_motor(config.MOTOR_FR, "Front-Right")
        test_single_motor(config.MOTOR_BL, "Back-Left")
        test_single_motor(config.MOTOR_BR, "Back-Right")
        
        print("Done. If any motor spun the wrong wheel, update mecanum/config.py.")
        
    except KeyboardInterrupt:
        print("\nAborted.")
        Board.setMotor(config.MOTOR_FL, 0)
        Board.setMotor(config.MOTOR_FR, 0)
        Board.setMotor(config.MOTOR_BL, 0)
        Board.setMotor(config.MOTOR_BR, 0)

if __name__ == '__main__':
    main()
