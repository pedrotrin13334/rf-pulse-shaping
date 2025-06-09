import numpy as np
from script.python_tools.wave_generator import SinCosWave

class NCO():
     
    def __init__(self, bit_resolution=16):
        [self.cos, self.sin] = SinCosWave(bit_resolution=bit_resolution).generate() # 
        self.current_sample_sin = 0
        self.current_sample_cos = 0
        self.current_index = 0 
        self.bit_resolution = bit_resolution

    def get_fcw(self, sampling_freq=122.88, desired_freq=17e6):
        return (desired_freq/sampling_freq)*2**self.bit_resolution 

    def step(self, FCW):
        self.current_index = (self.current_index + FCW) % (2**self.bit_resolution)
        self.current_sample_cos = self.cos[self.current_index]
        self.current_sample_sin = self.sin[self.current_index]

        return self.current_sample_cos, self.current_sample_sin

