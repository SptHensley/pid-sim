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



# m*x'' = -k*x - c*x' + u
# a =  (-k*x - c*x' + u)/m
# v = v + a*dt
# x = x + v*dt 

def simulate(kp, ki, kd, t = 20):
    x = 0
    v = 0
    integral = 0
    previous_err = 0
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


t, x = simulate(10, 5, 0)
plt.plot(t, x, label = "ki = 5")
t, x = simulate(10, 10, 0)
plt.plot(t, x, label = "ki = 10")
t, x = simulate(10, 15, 0)
plt.plot(t, x, label = "ki = 15")

plt.legend()
plt.show()

    