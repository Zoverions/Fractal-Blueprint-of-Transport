import numpy as np

def generate_tmt_chirp(t, tau_cut=0.002, tau_ring=0.05, f_qnm=250):
    # Metric Cut Phase (Gaussian) + Resealing Phase (Exponential)
    cut = np.exp(-(t**2) / (2 * tau_cut**2))
    ring = np.where(t >= 0, np.exp(-t / tau_ring), 0)
    osc = np.cos(2 * np.pi * f_qnm * t)
    return (cut + ring) * osc
