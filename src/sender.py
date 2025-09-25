#!/usr/bin/env python3
 
# Here we have the sender class, ferived from Participant, of SARG04

from participant import Participant
from qiskit import QuantumCircuit
from random import choice     #function used to randomly select one of the other states
from numpy.random import randint, poisson

class Sender(Participant):  #to heredit from Master class Participant
    def __init__(self, name='', original_bits_size = 0, debug=False):
        super().__init__(name, original_bits_size)
        self.possible_states = []        #used by the sender to let Bob reconstruct the message
        self.debug = debug

    def set_values(self, values=None):
        if values == None:
            self.values = list(randint(2, size=self.original_bits_size))
        else:
            self.values = values

    def clean_possible_states_string(self):
        self.possible_states = []
        return
    
    def get_possible_states_string(self):
        return self.possible_states

    #functions to get the states from |0> to |->
    def get_state_zero(self):
        qc = QuantumCircuit(1,1)
        return qc
    
    def get_state_one(self):
        qc = QuantumCircuit(1,1)
        qc.x(0)
        return qc
    
    def get_state_plus(self):
        qc = QuantumCircuit(1,1)
        qc.h(0)
        return qc
    
    def get_state_minus(self):
        qc = QuantumCircuit(1,1)
        qc.x(0)     #we apply transormation to obtain |1>
        qc.h(0)     #then apply h to obtain |->
        return qc
    
    def get_order(self, state, other_state):
        #to order the states in a way that the first one is always the state used to encode
        if state == "|0>" or state == "|1>":
            return [state, other_state]
        elif state == "|+>" or state == "|->":
            return [other_state, state]
        else:
            print("Error during ordering of states")
            exit(-1)

    def get_encoded_message_for_key(self, mu):
        encoded_message = []
        multi_photons = []  #to simulate PNS attack, so to check if the photon is sent with multiple qbits
        for i in range(len(self.axes)):
                        
            #calculating poisson distribution to calculate possible multi qbits in one photon provided:
            num_photons = poisson(mu)
            
            #here we assume that if the number of photon in the pulse is 0, the result is discarded and, since the value
            #will be send in the next iteration, we assume Bob received an empty pulse and notify Alice, so Alice send the value again.

            if self.axes[i] == 0:   #horizontal basis chosen for encoding i-th bit
                if self.values[i] == 0:
                    qc = self.get_state_zero()
                    state = "|0>"
                elif self.values[i] == 1:
                    qc = self.get_state_one()
                    state = "|1>"
                else:
                    print("Error during random bit generation of values in horizontal basis")
                    exit(-1)
                    
                #getting other possible states, that for both states are |+> or |->
                other_state = choice(["|+>", "|->"])

                #for safety reasons we order the state and other state as "|0> and |+>", "|0> and |->", "|1> and |+>", "|1> and |->"
                #otherwise the used state is always the first one
                possible_states_to_app = self.get_order(state, other_state)

                self.possible_states.append(possible_states_to_app)

                if self.debug:
                    print(f"Encoded state for bit {i}: {state}")
                    print(f"Chosen states to send for decoding on bit {i}: {state} or {other_state}")
                    print("-----------------------------------------------------------------")

            elif self.axes[i] == 1:  #state |+> or |->
                if self.values[i] == 0:
                    qc = self.get_state_plus()
                    state = "|+>"
                elif self.values[i] == 1: 
                    qc = self.get_state_minus()
                    state = "|->"
                else:
                    print("Error during random bit generation of values in diagonal basis")
                    exit(-1)
                    
                #getting other possible states, that for both states are |0> or |1>
                other_state = choice(["|0>", "|1>"])
                possible_states_to_app = self.get_order(state, other_state)
                self.possible_states.append(possible_states_to_app)
                if self.debug:
                    print(f"Encoded state for bit {i}: {state}")
                    print(f"Chosen states to send for decoding on bit {i}: {state} or {other_state}")
                    print("-----------------------------------------------------------------")
            else:
                print("Error during random bit generation of axes values")
                exit(-1)

            encoded_message.append(qc)
            #For simulating PNS attack:
            qc_multi = qc.copy()
            if num_photons == 0 or num_photons == 1:
                multi_photons.append(None)
            else:
                multi_photons.append(qc_multi)

        return encoded_message, multi_photons
    
    def derive_common_val(self, common_values_index):
        sifted_key= []
        for elem in common_values_index:
            sifted_key.append(self.axes[elem])
        #from list of bits to binary string:
        self.key = ''.join(map(str, sifted_key))

    def encrypt(self, message):
        if self.otp == b"":
            return None
        elif len(self.otp) >= len(message):
            encrypted = [a ^ b for a, b in zip(message, self.otp)]
            self.otp = None # Clear the OTP after use to ensure it is used only once
            return bytes(encrypted)
        else:
            print("Error: OTP is shorter than the message to encrypt, The parties have to generate a new key")
            return None
