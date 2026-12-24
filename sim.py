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
kps = [1, 10, 50]
x_list1 = list()
x_list2 = list()
x_list3 = list()
t_list = list()


# m*x'' = -k*x - c*x' + u
# a =  (-k*x - c*x' + u)/m
# v = v + a*dt
# x = x + v*dt 
for j in range(3):
    x = 0
    v = 0
    for i in range(2000):
        u = kps[j] * (target - x)
        a = (-k * x - c * v + u) / m
        v = v + a * dt
        x = x + v * dt
        if (j == 0):
            x_list1.append(x)
            t_list.append(i * dt)
        elif (j == 1):
            x_list2.append(x)
        else:
            x_list3.append(x)

plt.plot(t_list, x_list1)
plt.plot(t_list, x_list2, color = 'red')
plt.plot(t_list, x_list3, color = 'green')
plt.show()

    