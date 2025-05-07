import numpy as np
import pulpy.rf as rf 

class WindowGenerator():
     
    def generate(self, window_type, window_length, sigma = 0):
        """Gera a janela de acordo com o tipo especificado."""
        if window_type == 'hann':
            self.window = np.hanning(window_length)
        elif window_type == 'hamming':
            self.window = np.hamming(window_length)
        elif window_type == 'blackman':
            self.window = np.blackman(window_length)
        elif window_type == 'gaussian':
            self.window = np.exp(-0.5 * ((np.arange(window_length) - window_length/2) / 
                                      (sigma * window_length/2))**2)
        else:
            raise ValueError(f"Tipo de janela não suportado: {window_type}")
        return self.window

class PulseGenerator():
    def __init__(self):
        """
        Inicializa o gerador de pulsos.
        """
        self.pulse_params = {}  # Dicionário vazio se None
        self.window_generator = WindowGenerator()
        self.pulse = None
        self.current_window = None
        self.padded_window = None

    def setup_pulse_parameters(self, pulse_params={}):
        try:
            self.pulse_params = pulse_params
            self.pulse_type = pulse_params["pulse_type"]
            self.amplitude = pulse_params["amplitude"]

            #Parâmetros comuns a sinc e hard pulses

            self.sample_rate = pulse_params["sample_rate"]
            self.duration = pulse_params["duration"]
            self.samples_num =  int(np.floor(pulse_params["sample_rate"]*pulse_params["duration"]))
            if 'window' in pulse_params.keys():
                window = pulse_params['window']
                self.setup_window_parameters(window["type"],  window["length"])

        except Exception as error: 
            print("Pulse parameters not valid, try again")

    def setup_window_parameters(self, window_type, window_length, sigma=0):
        self.current_window = self.window_generator.generate(window_type, window_length, sigma)

    def generate(self):
        """Gera o pulso de acordo com o tipo especificado."""
        try:
            if self.pulse_type == 'sinc':
                time_vector = np.linspace(-self.pulse_params["n_crossings"], 
                                          self.pulse_params["n_crossings"],self.samples_num)
                self.pulse = self.amplitude * np.sinc(time_vector)

            elif self.pulse_type == 'hard':
              N_PAD = self.pulse_params["n_pad"] # Zero padding in the hard pulse
              self.pulse = np.zeros(self.samples_num + 2*N_PAD)
              self.pulse[N_PAD:-N_PAD] = self.amplitude
            
            elif self.pulse_type == 'slr':
                self.pulse = rf.slr.dzrf(
                self.pulse_params['Number_timepoints'],
                self.pulse_params['time_bandwidth'],
                self.pulse_params['rfpulse_type'],
                self.pulse_params['filter_type'],
                self.pulse_params['passband_ripple'],
                self.pulse_params['stopband_ripple'],
                True
            )
        except Exception as error:
            print("Not well Formatted dictionary")
            
        if self.current_window is not None:
            if len(self.pulse) > len(self.current_window):
                larger = len(self.pulse)
                padded_window = np.zeros(larger)
                width_mismatch = (larger - len(self.current_window)) // 2
                padded_window[width_mismatch:width_mismatch+len(self.current_window)] = self.current_window # coloca a janela centralizada no vetor de zeros

            else:

                larger = len(self.current_window)
                padded_pulse = np.zeros(larger)
                width_mismatch = (larger - len(self.pulse)) // 2
                padded_pulse[width_mismatch:width_mismatch+len(self.pulse)] = self.pulse
                self.pulse = padded_pulse  # Atualiza o pulso para o novo tamanho
                padded_window = self.current_window  # Usa a janela completa
            
            self.padded_window = padded_window

            return padded_window * self.pulse
        else:
            return self.pulse
        

