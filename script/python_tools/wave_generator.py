import numpy as np

class SinCosWave:
    def __init__(self, bit_resolution=16):
        
        self.bit_resolution = bit_resolution
        #self.t = np.arange(0, 1, 1/(2**bit_resolution))
        self.t = np.linspace(0, 2*np.pi, 2**bit_resolution)

    def generate(self):

        """ cos_wave = np.cos(2*np.pi * self.t)   # Componente I
        sin_wave = np.sin(2*np.pi * self.t)   # Componente Q """

        cos_wave = np.cos(self.t)   # Componente I
        sin_wave = np.sin(self.t)   # Componente Q """


        return cos_wave, sin_wave
    
    