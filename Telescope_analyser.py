import astropy.units as u
import numpy as np

D = float(input("Enter the Diameter of your Telescope's Mirror (in m): ")) * u.m
W = float(input("Enter the Wavelength of Light Detected (in nm): ")) * u.nm
S = float(input("Enter the signal received from star (in photons): ")) *u.photon
B = float(input("Enter background sky noise (in photons): ")) *u.photon
R = float(input("Enter the noise read by sensor (in electrons): ")) * u.electron

Theta_Rad = 1.22 * (W.to(u.m)/D)* u.rad
Theta_Arcsec = Theta_Rad.to(u.arcsec)

SNR = S.value / np.sqrt(S.value + B.value + R.value**2)

print(f"The angular resolution of your telescope is:{Theta_Arcsec: .4f} arcsec")
print(f"The signal to noise ratio(SNR) of detected star on sensor is:{SNR: .2f}")