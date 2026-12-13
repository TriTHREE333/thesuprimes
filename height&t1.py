import numpy as np
from scipy.optimize import optimize

R, u0, K = 1000, 2, 0.6

def g(a):
    return 2/np.cos(a) + (u0/K)*np.tan(a) - np.pi

low, high = 0.0, 1.5
while high - low > 1e-14:
    mid = (low + high) / 2
    if g(mid) < 0:
        low = mid
    else:
        high = mid
alpha = (low + high) / 2      

A  = R * np.sin(alpha)        
r  = R * np.cos(alpha)        
t1 = np.pi * r / u0           

print(f"{A:.16g}, {t1:.16g}")
print(f"{r:.16g}")
#------------------------------------------------------------------------------------
theta = np.pi * np.cos(alpha) / 2

phi_tot = np.pi * r / R #total angular span

def T(H):
    rho  = R - H / np.sin(alpha) #remaining radial distance from the top after traveling a vertical distance H down a slope at incline alpha
    beta = np.arccos(rho / R) 

work n progess
   


