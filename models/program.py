class Program:
    def __init__(self, program_id='', repeat='', time_spacer='', spacer_sequence=''):

        if isinstance(program_id, str) and isinstance(repeat, int) and isinstance(time_spacer, str) and isinstance(spacer_sequence, int): 
            self.program_id = program_id
            self.repeat = repeat
            self.time_spacer = time_spacer
            self.spacer_sequence = spacer_sequence
        else:
            raise Exception("Could not create instance of Contact")

    def details(self):
        return {
            'program_id': self.program_id,
            'repeat': self.repeat,
            'time_spacer': self.time_spacer,
            'spacer_sequence': self.spacer_sequence,
            
        }
