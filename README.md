# Telescope Angular Resolution & Sensor SNR Calculator

A Python CLI tool built with `astropy` and `numpy` that connects observational astronomy with sensor engineering to calculate two core telescope performance metrics:

1. **Angular Resolution (θ):** Calculates the diffraction-limited resolving power of a circular telescope mirror using the **Rayleigh Criterion** and converts radians into arcseconds via `astropy.units`.
2. **Detector Signal-to-Noise Ratio (SNR):** Evaluates the detection confidence of a star on a CCD/CMOS imaging sensor by combining photon shot noise, sky background noise, and electronic read noise.

---

## Physics & Equations

* **Rayleigh Criterion (Angular Resolution):**
  `θ_rad = 1.22 × (W / D)`
  *(Converted from radians to arcseconds automatically using `astropy.units`)*

* **Simplified CCD Signal-to-Noise Ratio:**
  `SNR = S / √(S + B + R²)`

Where:
* `D` = Telescope primary mirror diameter (m)
* `W` = Detected light wavelength (nm, converted to m via `W.to(u.m)`)
* `S` = Star signal (photons)
* `B` = Sky background noise (photons)
* `R` = Sensor electronic read noise (electrons)

---

## Installation & Usage

1. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the calculator:
   ```bash
   python Telescope_analyser.py
   ```

### Example Run (Hubble Space Telescope V-Band Parameters)
```text
Enter the Diameter of your Telescope's Mirror (in m): 2.4
Enter the Wavelength of Light Detected (in nm): 550
Enter the signal received from star (in photons): 10000
Enter background sky noise (in photons): 2000
Enter the noise read by sensor (in electrons): 10

The angular resolution of your telescope is: 0.0577 arcsec
The signal to noise ratio (SNR) of detected star on sensor is: 90.91
```

---

## Planned Upgrades
* Add multi-pixel aperture integration (`N_pix`) and thermal dark current.
* Classify detection confidence automatically using SNR thresholds.
* Support reading real `.fits` astronomical image headers directly.
