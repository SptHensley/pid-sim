# PID Control Simulator

A Python simulation of a mass on a spring, controlled with a PID controller, written from scratch.

## What it does

Simulates and graphs the behaviour of a mass on a spring when controlled with a PID loop. Uses the equation m*x'' = -k`*`x - c`*`x' + u, with parameter values m = 1 kg, k = 10 N/m, c = 0.5 kg/s.

## How it works

- **P (proportional):** measures the offset (error) of the position of the mass and applies a force towards the target proportional to the offset
- **I (integral):** measures the sum of error over time and applies a force proportional to this sum towards the target, removing offset when the system stays stable
- **D (derivative):** measures the rate of change of the error, and pushes in proportion to this rate of change. It opposes fast movement towards the target and adds damping and reduces overshoot and ringing

## Results

With P alone, the mass settles at kp / (k + kp), which is 0.5 for kp = 10.
- P: Kp = 10
- PI: Kp = 10, Ki = 10
- PD: Kp = 10, Kd = 2
- PID: Kp = 10, Ki = 10, Kd = 2

![PID step responses](pid_plot.png)

With Kp = 10 and Kd = 0, the integral gain must stay below c*(k + Kp) = 10 for the response to settle.

![Stability results](stability_limit.png)

| Controller | Kp, Ki, Kd | Settling time (±2%) | Overshoot |
| --- | --- | --- | --- |
| P | 10, 0, 0 | Never settles | 0% |
| PI | 10, 10, 0 | Never settles | 50% (first 20 s) |
| PD | 10, 0, 2 | Never settles | 0% |
| First PID | 10, 10, 2 | 6.14 s | 0% |
| Tuned PID | 10, 20, 6 | 1.13 s | 0.22% |

## Optimization
One variable at a time:
- Keeping Kp at 10, Kd at 2, a Ki of 15 caused settling time to be 4.62 s. Going higher saves about 0.05 s and adds a lot of overshoot

![PID with Ki tuned](ki_tuned.png)

- Keeping Kp at 10, Ki at 15, a Kd of 9 minimized settling time at 1.84 s, with 1.60% overshoot. Increasing Kd from 9 to 10 approximately doubles settling time and overshoot, with the overshoot exceeding the ±2% band.

![PID with Ki and Kd tuned independently](ki_kd_tuned.png)

Changing variables together (Constant Kp of 10):
- After optimizing one variable at a time, they were tuned together, as the gains affect each other
- A Ki of 20 and Kd of 6 returned a settling time of 1.13 s, and an overshoot of 0.22%. Increasing Ki to 21 lowers settling time further to 1.04 s, but overshoot jumps to 1.58%.

![Tuned PID](all_tuned.png)

## Limitations
- These results assume the controller can apply force instantaneously
- Gains would require retuning on hardware

## How to run
```
pip install numpy matplotlib
python sim.py
```
