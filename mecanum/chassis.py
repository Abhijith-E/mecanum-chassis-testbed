import time
import sys

try:
    import Board
except ImportError:
    print("Warning: Hiwonder Board module not found. Running in simulation/mock mode.")
    class MockBoard:
        def setMotor(self, port, speed):
            print(f"[Mock] Board.setMotor(port={port}, speed={speed})")
    Board = MockBoard()

from . import config

class MecanumChassis:
    def __init__(self):
        self.motor_fl = config.MOTOR_FL
        self.motor_fr = config.MOTOR_FR
        self.motor_bl = config.MOTOR_BL
        self.motor_br = config.MOTOR_BR
        
        self.dir_fl = config.DIR_FL
        self.dir_fr = config.DIR_FR
        self.dir_bl = config.DIR_BL
        self.dir_br = config.DIR_BR

    def stop(self):
        """Stop all motors."""
        self.set_velocity(0, 0, 0)

    def set_velocity(self, vx, vy, wz, speed=100):
        """
        Control the chassis movement.
        
        :param vx: Forward/Backward velocity (-100 to 100)
        :param vy: Left/Right strafe velocity (-100 to 100)
        :param wz: Rotational velocity (-100 to 100)
        :param speed: Global speed scaler (0 to 100)
        """
        
        # Calculate raw wheel speeds
        # Kinematic model for mecanum wheels
        v_fl = vx - vy - wz
        v_fr = vx + vy + wz
        v_bl = vx + vy - wz
        v_br = vx - vy + wz
        
        # Normalize if any motor exceeds the max range
        max_v = max(abs(v_fl), abs(v_fr), abs(v_bl), abs(v_br))
        if max_v > 100:
            scale = 100 / max_v
            v_fl *= scale
            v_fr *= scale
            v_bl *= scale
            v_br *= scale
            
        # Apply global speed scaling
        scaler = speed / 100.0
        v_fl *= scaler
        v_fr *= scaler
        v_bl *= scaler
        v_br *= scaler
        
        # Apply direction correction and clamp to integer
        v_fl = int(v_fl * self.dir_fl)
        v_fr = int(v_fr * self.dir_fr)
        v_bl = int(v_bl * self.dir_bl)
        v_br = int(v_br * self.dir_br)
        
        # Send to motors
        Board.setMotor(self.motor_fl, v_fl)
        Board.setMotor(self.motor_fr, v_fr)
        Board.setMotor(self.motor_bl, v_bl)
        Board.setMotor(self.motor_br, v_br)

    def move(self, vx, vy, wz):
        """Convenience method for set_velocity, using default config speed limit."""
        self.set_velocity(vx, vy, wz, config.MAX_SPEED)
