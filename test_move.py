
import time
import sys
import os

# Add parent directory to path to allow importing mecanum module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mecanum.chassis import MecanumChassis

def main():
    chassis = MecanumChassis()
    print("=== Mecanum Movement Test ===")
    print("Ensure enough space around the robot.")
    print("Press Ctrl+C to stop immediately.")
    
    try:
        input("Press Enter to start sequence...")
        
        print("1. Forward")
        chassis.move(50, 0, 0)
        time.sleep(1.5)
        chassis.stop()
        time.sleep(0.5)
        
        print("2. Backward")
        chassis.move(-50, 0, 0)
        time.sleep(1.5)
        chassis.stop()
        time.sleep(0.5)
        
        print("3. Strafe Left")
        chassis.move(0, 50, 0)
        time.sleep(1.5)
        chassis.stop()
        time.sleep(0.5)
        
        print("4. Strafe Right")
        chassis.move(0, -50, 0)
        time.sleep(1.5)
        chassis.stop()
        time.sleep(0.5)
        
        print("5. Rotate Left")
        chassis.move(0, 0, 50)
        time.sleep(1.5)
        chassis.stop()
        time.sleep(0.5)
        
        print("6. Rotate Right")
        chassis.move(0, 0, -50)
        time.sleep(1.5)
        chassis.stop()
        
        print("Test Complete.")
        
    except KeyboardInterrupt:
        print("\nSTOPPING.")
        chassis.stop()

if __name__ == '__main__':
    main()
