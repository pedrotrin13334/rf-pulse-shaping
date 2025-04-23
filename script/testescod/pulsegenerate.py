import numpy as np
import pulpy.rf as rf 

class PulseGenerator():
    def __init__(self, pulse_type, amplitude, Sr, duration, N = 30, slr_params=None):
        self.pulse_type = pulse_type
        self.amplitude = amplitude
        self.Sr = Sr
        self.duration = duration
        self.N = N
        self.slr_params = slr_params or {}

        self.samples_num = int(np.floor(Sr * duration))
        self.time_vector = np.linspace( -N, N, self.samples_num)
        self.pulse = None 

    def generate(self):

        if self.pulse_type == 'sinc':
            self.pulse = self.amplitude * np.sinc(self.time_vector)

        elif self.pulse_type == 'hard':
            self.pulse = np.zeros(self.samples_num + 2*self.N)
            self.pulse[self.N:-self.N] = self.amplitude

        
        elif self.pulse_type == 'slr':
    
            N = self.slr_params.get('N', 64)
            tb = self.slr_params.get('tb', 8)
            d1 = self.slr_params.get('d1', 0.01)
            d2 = self.slr_params.get('d2', 0.01)
            p_type = self.slr_params.get('p_type', 'ex')
            f_type = self.slr_params.get('f_type', 'ls')

            self.pulse = rf.slr.dzrf(N, tb, p_type, f_type, d1, d2, True)
        return self.pulse 

class WindowGenerator():
    def __init__(self, window_type, window_length, **window_params):
        self.window_type = window_type
        self.window_length = window_length
        self.window_params = window_params
        self.window = None
        
    def generate(self):
        if self.window_type == 'hann':
            self.window = np.hanning(self.window_length)
        elif self.window_type == 'hamming':
            self.window = np.hamming(self.window_length)
        elif self.window_type == 'blackman':
            self.window = np.blackman(self.window_length)
        elif self.window_type == 'gaussian':
            sigma = self.window_params.get('sigma', 0.5)
            self.window = np.exp(-0.5 * ((np.arange(self.window_length) - self.window_length/2) / (sigma * self.window_length/2))**2)
        else:
            raise ValueError(f"Unknown window type: {self.window_type}")
        return self.window
    
class PulseWindowCombiner:
    def __init__(self, pulse_generator, window_generator):
        self.pulse_generator = pulse_generator
        self.window_generator = window_generator

    def apply_window(self):
        pulse = self.pulse_generator.generate()
        window = self.window_generator.generate()

        if pulse is None or window is None:
            raise ValueError("Pulse ou janela não foram gerados corretamente.")

        # Ajusta tamanhos
        min_length = min(len(pulse), len(window))
        pulse = pulse[:min_length]
        window = window[:min_length]

        return pulse * window  # Retorna o pulso