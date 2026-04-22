# 🚀 Advanced PWM Signal Analyzer
### Day 17: BUILDCORED ORCAS — Technical Series

An engineering-grade **Pulse Width Modulation (PWM)** simulator built with Python. This tool visualizes how microcontrollers (like the Raspberry Pi Pico or Arduino) simulate analog voltages using high-speed digital switching.

---

## 📋 Technical Specifications
This simulator replicates a **Dual-Channel Oscilloscope** environment with the following features:

* **Dual-Trace Logic:** Two independent channels with separate frequencies and duty cycles.
* **Stacked Visualization:** Signals are vertically offset (0V and 4.5V bases) to allow side-by-side phase and frequency comparison.
* **Microsecond Precision:** Real-time calculation of **$T_{on}$** (High Time) and **$T_{off}$** (Low Time) based on the carrier frequency.
* **Reactive Load Simulation:** Virtual LED "Loads" use a mathematical color-interpolation engine to simulate brightness and glow intensity.
* **Vectorized Waveforms:** Uses `NumPy` to generate high-resolution square waves with zero-rise-time digital edges.

---

## 🛠️ The Tech Stack
* **Language:** Python 3.11
* **Math Engine:** `NumPy` (for period modulation and array masking)
* **Graphics:** `Matplotlib` (Interactive Widget API)
* **UI Components:** `FancyBboxPatch` for professional dashboard aesthetics.

---

## 📖 Engineering Concepts

### 1. The PWM Equation
The average voltage ($V_{avg}$) is determined by the ratio of the "On" time to the total period ($T$):

$$V_{avg} = V_{cc} \times \text{Duty Cycle}$$

Where **Duty Cycle** is $\frac{T_{on}}{T_{on} + T_{off}}$.

### 2. Why High Frequencies?
In this simulator, Channel A runs at **1000Hz**. In real hardware, we use high frequencies so that the "Load" (like a motor or an LED) cannot react fast enough to the individual pulses. Instead, the hardware "feels" only the average energy.

### 3. Microsecond Timing
If you are controlling a **Servo Motor**, the difference between $1000\mu s$ and $2000\mu s$ of "High Time" determines the physical angle of the motor arm. This simulator provides those exact timings in the "Technical Readout" panel.

---

## 🚀 Installation & Usage

1.  **Install Dependencies:**
    ```bash
    pip install numpy matplotlib
    ```

2.  **Run the Analyzer:**
    ```bash
    python technical_pwm_sim.py
    ```

3.  **Interaction:**
    * **Slider A:** Adjusts the pulse width of the Green Channel (1kHz).
    * **Slider B:** Adjusts the pulse width of the Blue Channel (400Hz).
    * **Dashboard:** Observe how the average voltage line (dashed) tracks perfectly with the slider movement.

---
