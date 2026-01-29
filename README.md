# Mecanum Chassis Module for ArmPi FPV

This module enables 4-wheel mecanum drive control for the Hiwonder ArmPi FPV robot, providing omnidirectional movement (forward/back, strafe left/right, rotate) using the existing Hiwonder Board/Motor drivers.

## 📁 Project Structure

```text
.
├── mecanum/
│   ├── __init__.py       # Package initialization
│   ├── chassis.py        # Core MecanumChassis class (Kinematics & Motor Control)
│   └── config.py         # Configuration: Pins, Directions, Speed Limits
├── test_motor.py         # Utility to test individual motors
├── test_move.py          # Utility to test full movement sequences
└── README.md             # This guide
```

## ⚙️  Mecanum Kinematics

Mecanum wheels allow movement in any direction by combining different wheel rotations. The rollers on the wheels are angled at 45°.

### Wheel Layout & Motor Mapping
> **Note:** Ensure your motors are connected to the Board ports as defined in `mecanum/config.py`.

- **FL (Front-Left)**: Port 1
- **FR (Front-Right)**: Port 2
- **BL (Back-Left)**: Port 3
- **BR (Back-Right)**: Port 4

### Movement Equations
To achieve a target velocity $(v_x, v_y, \omega_z)$:
- $v_x$: Forward velocity
- $v_y$: Strafe (sideways) velocity
- $\omega_z$: Rotational velocity

The required wheel speeds are:
$$
\begin{aligned}
V_{FL} &= v_x - v_y - \omega_z \\
V_{FR} &= v_x + v_y + \omega_z \\
V_{BL} &= v_x + v_y - \omega_z \\
V_{BR} &= v_x - v_y + \omega_z
\end{aligned}
$$

## 🚀 How to Run

### 1. Motor Verification (`test_motor.py`)
Run this first to verify that Motor 1 corresponds to Front-Left, Motor 2 to Front-Right, etc.

```bash
python3 test_motor.py
```
*Follow the on-screen prompts. If a wheel is wrong, edit `mecanum/config.py`.*

### 2. Movement Verification (`test_move.py`)
Demonstrates forward, backward, strafe, and rotation.

```bash
python3 test_move.py
```

## 🔌 Integration with ArmPi FPV Web UI

To use this with `webServer.py` or other ArmPi scripts:

1. **Import the module**:
   ```python
   # In webServer.py / app.py
   from mecanum.chassis import MecanumChassis
   
   # Initialize global chassis
   chassis = MecanumChassis()
   ```

2. **Replace Drive Logic**:
   Locate where the code handles D-pad or Joystick inputs. Instead of calling `Board.setMotor` manually for each wheel, call:
   ```python
   # Example: Joystick handling
   # vx: Forward/Back joy (-100 to 100)
   # vy: Left/Right joy (-100 to 100)
   # wz: Yaw buttons or rotation joy
   
   chassis.move(vx, vy, wz)
   ```

3. **Stop**:
   When buttons are released:
   ```python
   chassis.stop()
   ```

## 🔧 Troubleshooting

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| **One wheel spins backward** | Motor wire reversed or logic inverted | Set corresponding `DIR_` to `-1` in `mecanum/config.py`. |
| **Strafing moves diagonally** | One or more motors are weak or wheels slipping | Check config `MAX_SPEED`. Verify all wheels touch ground. |
| **Rotation direction inverted** | Rotational logic or motor mapping wrong | Swap `+/-` in `chassis.py` rotation logic OR check if left/right motors are swapped. |
| **Robot doesn't move** | Hiwonder `Board` module missing or power issue | Ensure `Board` is importable. Check battery switch. |

## 💡 Design Rationale

- **Modular**: Logic interacts with the hardware via `Board` but calculates speeds independently.
- **Maintainable**: Kinematics are isolated in `chassis.py`; motor params in `config.py`.
- **Extensible**: The `set_velocity` method accepts raw velocity vectors, making it compatible with ROS `cmd_vel` messages, AI path planners, or PID controllers for line following.
