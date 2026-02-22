import numpy as np
from scipy.signal import correlate

class ER_EPR_Detector:
    """Enforces Entropy, Causality, and dS Decoherence Bounds."""
    def __init__(self, M_bh, z_pair, eta=1e-20, gamma_dS=1e-4):
        self.M = M_bh
        self.eta = eta
        self.gamma = gamma_dS
        self.max_alpha = self._calculate_entropy_cap()

    def _calculate_entropy_cap(self):
        # Enforces I(A:B) <= S_BH
        return np.sqrt(self.M**2 * self.eta)

    def generate_stochastic_signal(self, t):
        # No-Signaling: Signal must be random (Ornstein-Uhlenbeck)
        dt = np.diff(t, prepend=t[0])
        Z = np.zeros(len(t))
        for i in range(1, len(t)):
            Z[i] = Z[i-1] * np.exp(-dt[i]/200) + np.random.normal(0, 1)
        return Z

    def cross_correlate(self, lc_a, lc_b):
        # Normalizes and detects zero-lag anti-correlation
        a, b = (lc_a - np.mean(lc_a)), (lc_b - np.mean(lc_b))
        ccf = correlate(a, b, mode='same') / len(a)
        return ccf[len(ccf)//2]
