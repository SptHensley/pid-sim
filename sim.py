import numpy as np
import matplotlib.pyplot as plt

m = 1 #mass, in kg
k = 10 #spring constant N/m
c = 0.5 #damping (N*s)/m (kg/s)
u = 0 #applied force in N
dt = 0.01 #change in time
x = 0 #position intially
v = 0 #initial velocity
target = 1 #controller

def simulate(kp, ki, kd, t = 20):
    x = 0
    v = 0
    integral = 0
    previous_err = target - x
    x_list = []
    t_list = []
    for i in range(round(t / dt)):
        error = target - x
        integral = integral + error * dt
        derivative = (error - previous_err) / dt
        u = kp * error + ki * integral + kd * derivative
        a = (-k * x - c * v + u) / m
        v = v + a * dt
        x = x + v * dt
        x_list.append(x)
        t_list.append(i * dt)
        previous_err = error
    return t_list, x_list 

def settling_time(t_list, x_list, target, band = 0.02):
    upper = target + target * band
    lower = target - target * band
    for i in range(len(x_list)):
        j = len(x_list) - 1 - i
        if x_list[j] > upper or x_list[j] < lower:
            if(j == len(x_list) - 1):
                return None
            else:
                return t_list[j]

def metrics(t, x):
    overshoot = max(0, (((max(x) - target) / target ) * 100))
    s = settling_time(t, x, target)
    return s, overshoot

t, x = simulate(10, 20, 6, 20)
print(metrics(t, x))

plt.plot(t, x, label = "Tuned")

t, x = simulate(10, 10, 2, 20)
plt.plot(t, x, color = "red", label = "First PID")
plt.xlabel("Time (s)")
plt.ylabel("Distance (m)")
plt.title("First PID and Tuned PID response")
plt.legend()
plt.show()

    