# Lab 09 · How noisy is POMM?
# Run from the Lab09 folder:  python pomm_noise.py
# Write each step under its comment. Run after every step.

# ---------------------------------------------------------------- In class

# Step 1. Import NumPy and Matplotlib. Read columns 2, 8 and 10 with np.loadtxt.
#         Print the shape and the first three rows.

import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("data/POMM.NA.tenv3",skiprows = 1, usecols = [2,8,10])
#print("shape:",data.shape)
#print(data[:3])




# Step 2. Make year, east_mm and north_mm from the three columns.

year = data[:,0]
east_mm = data[:,1] * 1000
north_mm = data[:,2] * 1000

#print(year, east_mm, north_mm)


# Step 3. Keep the days before the earthquake (year < 2004.742).
# Make t and east. Print how many days, and the first and last year.

before = year < 2004.742

t = year[before]
east = east_mm[before]
north = north_mm[before]

print(f"Days:{year}, First Year:{year[0]}, Last Year:{year[-1]}")


# Step 4. Plot east against t. Save results/east_raw.png.



plt.plot(t,east,',')
plt.xlabel("Year")
plt.ylabel("East Position (mm)")
plt.title("POMM East Position prior to 2004 Earthquake")
plt.savefig('results/east_raw.png')
plt.close()
# Step 5. Fit a straight line with np.polyfit. Print slope and intercept.

slope = np.polyfit(t,east,1)



print(f"Slope coeficient:{slope[0]}, Intercept : {slope[1]}")



# Step 6. Make trend and residual. Plot the residual. Save results/east_residual.png.

trend = slope[0] * t + slope[1]
residual = east - trend


plt.plot(t,east,'.')
plt.plot(t,trend,'-')
plt.xlabel("Year")
plt.ylabel("East Position (mm)")
plt.title("POMM East Position + trend line prior to 2004 Earthquake")
plt.savefig("results/east+trend.png")
plt.close()



plt.plot(t,residual,'.')
plt.savefig("results/east_detrended.png")
plt.show()





# Step 7. Print the standard deviation of east and of residual.


# Step 8. Add assert checks for the slope and the residual standard deviation.


# ---------------------------------------------------------------- Homework

# H1. Write detrend(t, x) and test it on hand-worked examples.


# H2. Detrend the North component with your function. Save results/north_residual.png.


# H3. Divide the Lab 07 offsets by your standard deviations.


# H4. Read data/CRBT.NA.tenv3 and keep the days from 2005.0 onward. Detrend east and north
#     with your function. Plot both residuals. Save results/crbt_residual.png.
