class TestVectorWriter():
    def __init__(self, pulse_file):
        self.pulse_file = pulse_file  # nome do arquivo .txt de saída

    def write_vector(self, fixed_vector):
         with open(self.pulse_file, 'w') as file:
             for sample in fixed_vector:
                 file.write(sample + '\n')  # chama o método que converte pra binário

