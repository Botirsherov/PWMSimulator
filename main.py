import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, CheckButtons
from matplotlib.patches import Circle, FancyBboxPatch

VCC = 3.3
FREQ_CH1 = 1000  
FREQ_CH2 = 400   
THEME = {
    'bg': "#444450CE",
    'panel': '#444450CE',
    'ch1': "#ff0000", 
    'ch2': "#f6ff00", 
    'text': '#e2e2e2',
    'grid': '#1f1f2e'
}

class PWMOscilloscope:
    def __init__(self, ax, color, label, offset):
        self.ax = ax
        self.color = color
        self.offset = offset
        self.label = label
        
        self.line, = ax.plot([], [], color=color, lw=1.5, label=label)
        self.avg_line = ax.axhline(y=offset, color=color, ls='--', alpha=0.4, lw=1)
        self.fill = None

    def update(self, t, duty, freq):
        period = 1.0 / freq
        v = np.where((t % period) < (duty / 100.0 * period), VCC, 0)
        v_offset = v + self.offset
        v_avg = (duty / 100.0 * VCC) + self.offset

        self.line.set_data(t * 1000, v_offset) 
        self.avg_line.set_ydata([v_avg, v_avg])
        
        if self.fill:
            self.fill.remove()
        self.fill = self.ax.fill_between(t * 1000, self.offset, v_offset, color=self.color, alpha=0.1)
        return v_avg - self.offset

class TechnicalPWMSimulator:
    def __init__(self):
        self.fig = plt.figure(figsize=(14, 9), facecolor=THEME['bg'])
        self.fig.suptitle("ADVANCED PWM SIGNAL ANALYZER", color=THEME['ch1'], fontsize=16, fontweight='bold')
        
        self.ax_scope = plt.axes([0.08, 0.35, 0.60, 0.55], facecolor=THEME['panel'])
        self.ax_rack = plt.axes([0.72, 0.35, 0.22, 0.55], facecolor=THEME['bg'])
        self.ax_rack.axis('off')
        
        self.ch1 = PWMOscilloscope(self.ax_scope, THEME['ch1'], "CHANNEL A", 0)
        self.ch2 = PWMOscilloscope(self.ax_scope, THEME['ch2'], "CHANNEL B", 4.5)
        
        self.setup_scope_visuals()
        self.setup_rack_components()
        self.setup_sliders()
        
        self.update(None)
        plt.show()

    def setup_scope_visuals(self):
        self.ax_scope.set_xlim(0, 5) 
        self.ax_scope.set_ylim(-0.5, 9)
        self.ax_scope.set_xlabel("Time (ms)", color=THEME['text'])
        self.ax_scope.set_ylabel("Bus Voltage (V)", color=THEME['text'])
        self.ax_scope.grid(True, which='both', color=THEME['grid'], linestyle='-', alpha=0.5)
        self.ax_scope.tick_params(colors=THEME['text'])
        for s in self.ax_scope.spines.values(): s.set_color(THEME['grid'])

    def setup_rack_components(self):
        
        self.led1 = Circle((0.3, 0.85), 0.1, transform=self.ax_rack.transAxes)
        self.led2 = Circle((0.7, 0.85), 0.1, transform=self.ax_rack.transAxes)
        self.ax_rack.add_patch(self.led1)
        self.ax_rack.add_patch(self.led2)
        
        self.ax_rack.text(0.3, 0.72, "LOAD A", color=THEME['ch1'], ha='center', fontsize=9)
        self.ax_rack.text(0.7, 0.72, "LOAD B", color=THEME['ch2'], ha='center', fontsize=9)

        self.readouts = {}
        positions = [0.50, 0.35, 0.20, 0.05]
        labels = ["DUTY CYCLE", "AVG VOLTAGE", "HIGH TIME", "LOW TIME"]
        
        for i, pos in enumerate(positions):
            
            rect = FancyBboxPatch((0.05, pos), 0.9, 0.12, boxstyle="round,pad=0.01",
                                  facecolor=THEME['panel'], edgecolor=THEME['grid'], 
                                  transform=self.ax_rack.transAxes)
            self.ax_rack.add_patch(rect)
            self.ax_rack.text(0.1, pos+0.08, labels[i], color='#777788', fontsize=7, transform=self.ax_rack.transAxes)
            
            t1 = self.ax_rack.text(0.3, pos+0.03, "--", color=THEME['ch1'], fontsize=11, fontweight='bold', ha='center', transform=self.ax_rack.transAxes)
            t2 = self.ax_rack.text(0.7, pos+0.03, "--", color=THEME['ch2'], fontsize=11, fontweight='bold', ha='center', transform=self.ax_rack.transAxes)
            self.readouts[labels[i]] = (t1, t2)

    def setup_sliders(self):
        ax_s1 = plt.axes([0.15, 0.18, 0.7, 0.03], facecolor=THEME['panel'])
        ax_s2 = plt.axes([0.15, 0.12, 0.7, 0.03], facecolor=THEME['panel'])
        
        self.slider1 = Slider(ax_s1, 'CH A % ', 0, 100, valinit=50, color=THEME['ch1'])
        self.slider2 = Slider(ax_s2, 'CH B % ', 0, 100, valinit=20, color=THEME['ch2'])
        
        self.slider1.on_changed(self.update)
        self.slider2.on_changed(self.update)

    def update(self, val):
        t = np.linspace(0, 0.005, 2000) 
        d1, d2 = self.slider1.val, self.slider2.val
        
        vavg1 = self.ch1.update(t, d1, FREQ_CH1)
        vavg2 = self.ch2.update(t, d2, FREQ_CH2)
        
        self.led1.set_facecolor((0, d1/100, d1/200 + 0.1))
        self.led2.set_facecolor((0, d2/200 + 0.1, d2/100))

        self.readouts["DUTY CYCLE"][0].set_text(f"{d1:.1f}%")
        self.readouts["DUTY CYCLE"][1].set_text(f"{d2:.1f}%")
        
        self.readouts["AVG VOLTAGE"][0].set_text(f"{vavg1:.2f}V")
        self.readouts["AVG VOLTAGE"][1].set_text(f"{vavg2:.2f}V")

        p1_us, p2_us = 1e6/FREQ_CH1, 1e6/FREQ_CH2
        self.readouts["HIGH TIME"][0].set_text(f"{p1_us*(d1/100):.0f}µs")
        self.readouts["HIGH TIME"][1].set_text(f"{p2_us*(d2/100):.0f}µs")
        self.readouts["LOW TIME"][0].set_text(f"{p1_us*(1-d1/100):.0f}µs")
        self.readouts["LOW TIME"][1].set_text(f"{p2_us*(1-d2/100):.0f}µs")

        self.fig.canvas.draw_idle()

if __name__ == "__main__":
    TechnicalPWMSimulator()