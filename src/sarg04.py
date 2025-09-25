#!/usr/bin/env python3

#Here we have the main class of SARG04
from sarg04_algorithm import SARG04Algorithm
import sys
from time import sleep

class SARG04:
    def __init__(self):
        self.sarg04_algorithm = SARG04Algorithm()
        self.debug = False
        #Simulators taken from documentation
        self.backends = [
            'aer_simulator',   # Ideal simulator for measuring QC
            'fake_Armonk',     # Real simulator for measuring QC, with 1 qbit backend       
            'fake_Athens',     # 5 qbit backend
            'fake_Belem',      # 5 qbit backend
            'fake_Bogota',     # 5 qbit backend
            'fake_Rome',       # 5 qbit backend
            'fake_Casablanca', # 7 qbit backend
            'fake_Guadalupe',  # 16 qbit backend
            'fake_Algiers',    # 27 qbit backend
            'fake_Auckland',   # 27 qbit backend
            'fake_Cairo',      # 27 qbit backend
            'fake_Geneva',     # 27 qbit backend
            'fake_Hanoi',      # 27 qbit backend
            'fake_Mumbai',     # 27 qbit backend
            'fake_Brisbane',   # 127 qbit backend
            'fake_Cusco',      # 127 qbit backend
            'fake_Kyoto',      # 127 qbit backend
            'fake_Torino',     # 133 qbit backend
            'fake_Fez'         # 156 qubit backend.
        ]
        self.current_backend = None
        self.interactive_mode = True       #If we initialize this class, the algorithm has been called in interactive mode
        self.is_selected_backend = False

    def run(self):
        #execution choice instance:
        self.Menu()

    ## Loop to run the main menu
    def Menu(self):
        while True:
            try:
                ## checking if a backend has been selected
                self.is_selected_backend = self.current_backend != None
                self.Options()
                self.Select_option()
            except Exception as _:
                pass

    
    ## Main menu
    def Options(self):
        print("-----------------------------------------------------------------")
        print('SARG04 Quantum Key Distribution Algorithm simulator main menu')
        print('[1] See available Backends')
        print('[2] Select Backend')
        if self.debug == False:
            print('[3] To activate debug mode')
        else:
            print('[3] To deactivate debug mode')
        if self.is_selected_backend:
            print('\tCurrent Backend for running SARG04 algorithm: ' + str(self.current_backend))
            print('[4] Run Algorithm')
        print('[0] Exit\n')


    def Select_option(self):
        option = int(input('-> Select an option number: '))
        if option == 0:
            print("Thanks for using SARG04 Quantum Algorithm Simulator")
            exit(0)
        elif option == 1:
            self.print_fake_backends()

        elif option == 2:
            max_len = len(self.backends)
            try:
                choice = int(input('Please insert the number of the available backend or write \'-1\' to exit this selection: '))
                if choice == -1:
                    print('\nGoing back to main menu\n')
                    return
                elif choice >= 0 and choice < max_len:
                    self.current_backend = self.backends[choice]
                    return
                else:
                    print('\nInvalid choice, please try again choosing one to see the options\n')
                    return True
            except ValueError:
                print("\nPlease, next time insert a number\n")
                
        elif option == 3:
            if self.debug == False:
                self.debug = True
            else:
                self.debug = False

        elif option == 4 and self.is_selected_backend:
            original_bits_size = int(input('---> Specify number of qbits to send (max 10000): '))
            try:
                if original_bits_size <= 0:
                    raise ValueError('Maximum message length must be positive (> 0)\n')
                if original_bits_size > 10000:
                    raise ValueError('Maximum message length must be smaller than or equal to 10000\n')
            except ValueError as e:
                print("-----> " + str(e))
                return
            
            try:
                attack_input = input('---> Do you want to simulate the presence of an attacker? (y/n): ').lower()
                if attack_input not in ['y', 'n']:
                    raise ValueError("Please insert 'y' for yes or 'n' for no")
                attack_alg = True if attack_input == 'y' else False
            except ValueError as e:
                print("-----> " + str(e))
                return
            if attack_alg:
                try:
                    interception_density = float(input('---> Specify the interception density (0.0 - 1.0): '))
                    if interception_density < 0.0 or interception_density > 1.0:
                        raise ValueError('Interception density must be between 0.0 and 1.0')
                except ValueError as e:
                    print("-----> " + str(e))
                    return

                try:
                    mu = float(input('---> Specify the mean photon per pulse (0.1 - 5): '))
                    if mu < 0.1 or mu > 5:
                        raise ValueError('Interception density must be between 0.1 and 5')
                except ValueError as e:
                    print("-----> " + str(e))
                    return
            else:
                interception_density = 0.0
                mu = 0.1

            print(f"Running SARG04 algorithm with backend {self.current_backend}, message size {original_bits_size}, interception density {interception_density} and mu {mu}")
            self.sarg04_algorithm.run(
                self.current_backend, original_bits_size, self.debug, self.interactive_mode, interception_density, dir='', mu = mu, attack_alg=attack_alg)          


    def print_fake_backends(self):
        print('\nAvailable backends:')
        backends_description = [
            "is an ideal simulator for measuring quantum circuits, it does not have real errors.",
            "is a 1 qbit backend that act as mock of the real one.", 
            "is a 5 qbit backend that act as mock of the real one.",
            "is a 5 qbit backend that act as mock of the real one.", 
            "is a 5 qbit backend that act as mock of the real one.",
            "is a 5 qbit backend that act as mock of the real one.",
            "is a 7 qbit backend that act as mock of the real one.",  
            "is a 16 qbit backend that act as mock of the real one.",
            "is a 27 qbit backend that act as mock of the real one.", 
            "is a 27 qbit backend that act as mock of the real one.",
            "is a 27 qbit backend that act as mock of the real one.",
            "is a 27 qbit backend that act as mock of the real one.",
            "is a 27 qbit backend that act as mock of the real one.",
            "is a 27 qbit backend that act as mock of the real one.", 
            "is a 127 qbit backend that act as mock of the real one.",  
            "is a 127 qbit backend that act as mock of the real one.",  
            "is a 127 qbit backend that act as mock of the real one.",  
            "is a 133 qbit backend that act as mock of the real one.",
            "is a 156 qubit backend that act as mock of the real one."     
        ]
        
        for i in range(len(self.backends)):
            print(str(i) + ') ' + self.backends[i] + ' ' + backends_description[i])
        print()

#to let the algorithm run
if __name__ == '__main__':
    if len(sys.argv) > 1:
        if sys.argv[1] == '--help' or sys.argv[1] == '-h':
            print("Usage: python sarg04.py [options]")
            print("Options:")
            print("No option mode: algorithm will run in interactive mode\n")
            print("For automatic execution, you have to use the following options:")
            print("1) -b <backend_name>: Specify the backend to use")
            print("\tThe backends you can choose are the following:")
            print('\t- aer_simulator\t -> it is an ideal simulator for measuring quantum circuits, it does not have any limitations or real errors\n',
            '\t- fake_Armonk\t -> is a 1 qbit backend that act as mock of the real one\n',
            '\t- fake_Athens\t -> is a 5 qbit backend that act as mock of the real one\n',
            '\t- fake_Belem\t -> is a 5 qbit backend that act as mock of the real one\n',
            '\t- fake_Bogota\t -> is a 5 qbit backend that act as mock of the real one\n',
            '\t- fake_Rome\t -> is a 5 qbit backend that act as mock of the real one\n',  
            '\t- fake_Casablanca-> is a 7 qbit backend that act as mock of the real one\n',
            '\t- fake_Guadalupe -> is a 16 qbit backend that act as mock of the real one\n',
            '\t- fake_Algiers\t -> is a 27 qbit backend that act as mock of the real one\n',
            '\t- fake_Auckland\t -> is a 27 qbit backend that act as mock of the real one\n',
            '\t- fake_Cairo\t -> is a 27 qbit backend that act as mock of the real one\n',
            '\t- fake_Geneva\t -> is a 27 qbit backend that act as mock of the real one\n',
            '\t- fake_Hanoi\t -> is a 27 qbit backend that act as mock of the real one\n',
            '\t- fake_Mumbai\t -> is a 27 qbit backend that act as mock of the real one\n',  
            '\t- fake_Brisbane\t -> is a 127 qbit backend that act as mock of the real one\n',
            '\t- fake_Cusco\t -> is a 127 qbit backend that act as mock of the real one\n',
            '\t- fake_Kyoto\t -> is a 127 qbit backend that act as mock of the real one\n',     
            '\t- fake_Torino\t -> is a 133 qbit backend that act as mock of the real one\n',     
            '\t- fake_Fez\t -> is a 156 qubit backend that act as mock of the real one\n'         
            )
            print("2) -s <size>: Specify the size of the message to send (max 10000 bits)")
            print("3) -r <number>: Specify the number of times to repeat the execution (default is 1)")
            print("4) -i <number>: Specify the interception density, i.e. the probability that an attacker will intercept the qbits. " \
            "Default is 0 and the values have to be between 0 and 1")
            print("5) -d <directory>: Specify the directory where to save the results (default is current directory)\n")
            print("6) -m <number>: Specify a different mean photon pulse. Default is 0.1\n")
            print("7) -NA for No Attacker if you do not want neigher and active nor passive attacker\n")
            print("Example: python sarg04.py -b fake_Geneva -s 1024 -d ../results/fake_Geneva/1024/result_fake_Geneva_p_0_1024/ -r 50 -i 0")
            print("This will run the SARG04 algorithm with the fake_Geneva backend,\nsending a message of 1024 bits," \
            "saving the results in the specified directory,\nrepeating the execution 50 times\nwith an interception density of 0.")
            exit(0)

        elif len(sys.argv) >= 5 and '-b' in sys.argv and '-s' in sys.argv:
            backend = ''
            original_bits_size = 0

            backend_index = sys.argv.index('-b') + 1
            message_length_index = sys.argv.index('-s') + 1

            if sys.argv[backend_index] in SARG04().backends:
                backend = sys.argv[backend_index]    
            else:
                print(f"Invalid backend: {backend}. Please choose a valid backend.")
                exit(1)
            try:
                original_bits_size = int(sys.argv[message_length_index])
                if original_bits_size <= 0 or original_bits_size > 10000:
                    raise ValueError("Message length must be a positive integer and less than or equal to 10000.")
            except ValueError as e:
                print(f"Invalid message length: {e}")
                exit(1)

            repeat_count = 1  # Default repeat count
            repeat_index = 0  # Default repeat index
            interception_density = 0  # Default interception density
            interception_index = 0  # Default interception index
            dir_index = 0  # Default directory index
            dir = '../results/'  # Default directory
            mu_index = 0
            mu = 0.1
            attack_alg = True

            if '-r' in sys.argv:
                try:
                    repeat_index = sys.argv.index('-r') + 1
                    repeat_count = int(sys.argv[repeat_index])
                    if repeat_count <= 0 or repeat_count > 300:
                        raise ValueError("Repeat count must be a positive integer and less or equal to 300.")

                except (ValueError, IndexError):
                    repeat_count = 1
                    print("Invalid repeat count, defaulting to 1.")
            
            if '-i' in sys.argv:
                try:
                    interception_index = sys.argv.index('-i') + 1
                    interception_density = float(sys.argv[interception_index])
                    if interception_density < 0 or interception_density > 1:
                        raise ValueError("Interception count must be a positive integer and less or equal to 1.")

                except (ValueError, IndexError):
                    interception_density = 0.0
                    print("Invalid Interception count, defaulting to 0.")

            if '-d' in sys.argv:
                try:
                    dir_index = sys.argv.index('-d') + 1
                    dir = sys.argv[dir_index]
                    if not dir.endswith('/'):
                        dir += '/'
                except (ValueError, IndexError):
                    dir = '../results/'
                    print("Invalid directory, defaulting to '../results/'")
                
            if '-m' in sys.argv:
                try:
                    mu_index = sys.argv.index('-m') + 1
                    mu = float(sys.argv[mu_index])
                    if mu < 0.1 or mu > 5:
                        raise ValueError("Mu must be more or equal to 0.1 and less or equal to 5.")

                except (ValueError, IndexError):
                    mu = 0.1
                    print("Invalid mu, defaulting to 0.1")

            if '-NA' in sys.argv:
                print("Running SARG04 algorithm without any attacker")
                attack_alg = False

            #now instead of being stuck in menu of interactive mode, we run the algorithm so that it terminates when a run is finished
            i = 0
            while i < repeat_count:
                print(f"execution {i+1} of {repeat_count} with backend {backend}, message size {original_bits_size}, interception density of {interception_density} and mu of {mu}")
                sarg04Algorithm = SARG04Algorithm()
                sarg04Algorithm.run(
                    backend, original_bits_size, debug=False, interactive_mode=False, interception_density=interception_density, dir = dir, mu=mu, attack_alg=attack_alg)  
                i += 1
                sleep(2)    #to avoid naming errors
        else:
            print("The input format string is not well formed, please try 'sarg04.py -h' or 'sarg04.py --help' to see the usage")
            exit(1)
    else:
        print("executing simulator in interactive mode.\nTry to pass --help or -h as parameters to see the option of automatic execution")
        sarg04 = SARG04()
        sarg04.run()