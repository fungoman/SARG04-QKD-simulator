#!/usr/bin/env python3

#Attacker entity class in SARG04 implementation

from participant import Participant
from execute import Execute
from qiskit import QuantumCircuit

class Attacker(Participant):
    def __init__(self, name='', original_bits_size=0, debug=False, backend='aer_simulator', receiver_id=1):
        super().__init__(name, original_bits_size)
        self.receiver_id = receiver_id
        self.debug = debug
        self.value_index = []
        self.reconstructed_states = []
        self.intercepted = []
        self.simulator = Execute(backend)
        self.common_val = []

    #general functions
    def get_reconstructed_states(self):
        return self.reconstructed_states
    #functions to let Eve encode the message for Bob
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
        
    def derive_common_val(self, common_values_index):
        # When Eve measured, she could have not known if she got the correct value or not,
        # since Alice send the possible states strings only when Bob notifies that he has
        # received all the photons.
        # This function is used for both PNS and IR attack to get the indexes for the value in common between adversary and genuine participants
        sifted_key= []
        eve_common_values = []
        for elem in common_values_index:
            if elem in self.intercepted:   #Eve only saves the values she intercepted, since she cannot know the others
                eve_common_values.append(elem)
                if self.values[elem] != None:
                    sifted_key.append(self.axes[elem])
        #from list of bits to binary string:
        self.key = ''.join(map(str, sifted_key))
        return eve_common_values

    ########################## for IR attack ##################################
    def decode_photon(self, photon, i):  
        result = self.simulator.simulate(photon, self.axes[i])  # Execute the circuit and get one result as integer
        self.values[i] = result
        return result
    
    def encode_photon(self, result, i):
        if self.axes[i] == 0:   #horizontal basis chosen for encoding i-th bit
            if result == 0:
                qc = self.get_state_zero()
            elif result == 1:
                qc = self.get_state_one()
            else:
                print("Error during random bit generation of values in horizontal basis")
                exit(-1)

        elif self.axes[i] == 1:
            if result == 0:
                qc = self.get_state_plus()
            elif result == 1: 
                qc = self.get_state_minus()
            else:
                print("Error during random bit generation of values in diagonal basis")
                exit(-1)
        else:
            print("Error during random bit generation of axes values")
            exit(-1)
        return qc

            
    def intercept_and_resend(self, photon, i):
        #To save what photons she intercepted
        self.intercepted.append(i)
        #first she impersonates Bob, by decoding the single photons she gets:
        reconstructed_value = self.decode_photon(photon, i)
        #Then she encodes the result according to her result and basis
        qc= self.encode_photon(reconstructed_value, i)
        return qc
    
    ########################## for PNS attack    ##################################

    def check_orthogonality(self, possible_states, reconstructed_state):
        #if |0> then its orthogonal is |1>, so the other state has been sent
        #if !+> then its orthogonal is |->, so the other state has been sent
        if reconstructed_state == "|0>":
            if possible_states[0] == "|1>" or possible_states[1] == "|1>":
                return True
            
        elif reconstructed_state == "|1>":
            if possible_states[0] == "|0>" or possible_states[1] == "|0>":
                return True
            
        elif reconstructed_state == "|+>":
            if possible_states[0] == "|->" or possible_states[1] == "|->":
                return True
            
        elif reconstructed_state == "|->":
            if possible_states[0] == "|+>" or possible_states[1] == "|+>":
                return True
        
        else:
            return False

    def decode_message(self, message, possible_states):
        for i, qc in enumerate(message):
            if i%1000 == 0 and i != 0:
                print(f"Eve Executed {i} bit operations with PNS attack")

            if qc is None:
                self.values.append(None)
                if self.debug:
                    print(f"Eve did not intercept photon {i}, since it was a single photon")

            else:
                #On the contrary of Intercept Resend attack, here Eve can save in memory the intercepted double photons and wait
                #for Alice to send the possible states strings, so she can also check the orthogonality of the reconstructed state

                self.intercepted.append(i)   #she intercepted this photon from PNS attack
                result = self.simulator.simulate(qc, self.axes[i])  # Execute the circuit and get one result as integer
                if self.axes[i] == 0:
                    if result == 0:
                        reconstructed_state = "|0>"
                    else:
                        reconstructed_state = "|1>"

                    self.reconstructed_states.append(reconstructed_state)
                    if self.debug:
                        print(f"Eve reconstructed state for qbit {i}: {reconstructed_state}, result was {result} for axes {self.axes[i]}")
                        print(f"Alice sent that the possible states were: {possible_states[i]}")

                    if self.check_orthogonality(possible_states[i], reconstructed_state):
                        self.values.append(1)   #it's 1 since Bob knows Alice sent a diagonal basis
                        self.value_index.append(i)
                    else:   #appending None to remember a non conclusive result
                        self.values.append(None)

                elif self.axes[i] == 1:
                    if result == 0:
                        reconstructed_state = "|+>"
                    else:
                        reconstructed_state = "|->"

                    self.reconstructed_states.append(reconstructed_state)
                    if self.debug:
                        print(f"Reconstructed state for qbit {i}: {reconstructed_state}, result was {result} for axes {self.axes[i]}")
                        print(f"Alice sent that the possible states were: {possible_states[i]}")

                    if self.check_orthogonality(possible_states[i], reconstructed_state):
                        self.values.append(0)   #it's 0 since Bob knows Alice sent a horizontal basis
                        self.value_index.append(i)
                    else:   #appending None to remember a non conclusive result
                        self.values.append(None)

                else:       #here Bob or Eve wrongly measured with a horizontal basis
                    print(f"Axes error in iteration {i}")
                    continue  
        
        values_for_key = []
        for value in self.values:
            if value != None:
                values_for_key.append(value)

        self.key = ''.join(map(str, values_for_key))

        if self.debug:
            print(f"Bob's derived key: {str(self.key)}") 
            print(f"Qbit index to send to Alice: {self.value_index}")

    
    def get_mutual_info(self, half_alice_key, half_bob_key, common_values_index, eve_common_values):
        #first she looks if the value on which she has info is in the exchanged part
        to_check = []

        #getting middle element of common_value_index
        middle_elem = common_values_index[len(common_values_index)//2]

        for elem in self.intercepted:
            if elem < middle_elem:
                to_check.append(elem)
            else:
                break
        mutual_information = 0
        for elem in to_check:
            # Check existence to avoid IndexError
            if elem in common_values_index and elem in eve_common_values:
                elem_index_ab = common_values_index.index(elem)
                elem_index_e = eve_common_values.index(elem)
                # Check index bounds first
                if (elem_index_ab < len(half_alice_key) and elem_index_ab < len(half_bob_key) and elem_index_e < len(self.key)):
                    if half_alice_key[elem_index_ab] == half_bob_key[elem_index_ab] and half_alice_key[elem_index_ab] == self.key[elem_index_e]:      #the first to discard measurement errors
                        mutual_information +=1
        return mutual_information