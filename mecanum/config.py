# Config for Meccanum Chassis

# Motor Port Mappings (Board.setMotor ports)
# Assumes motors connected to ports 1, 2, 3, 4
MOTOR_FL = 1  # Front-Left
MOTOR_FR = 2  # Front-Right
MOTOR_BL = 3  # Back-Left
MOTOR_BR = 4  # Back-Right

# Motor Directions (1 for normal, -1 for reversed)
# Adjust these if a wheel spins backwards for positive speed
DIR_FL = 1
DIR_FR = 1
DIR_BL = 1
DIR_BR = 1

# Speed Limits
MAX_SPEED = 100  # Maximum PWM duty cycle (0-100)
MIN_SPEED = 0
