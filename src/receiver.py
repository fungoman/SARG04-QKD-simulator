#!/usr/bin/env python3

#This code simulates a receiver that receives a message from a sender
from participant import Participant
from execute import Execute

class Receiver(Participant):
    def __init__(self, name='', original_bits_size=0, debug=False, backend='aer_simulator', receiver_id=0):
        super().__init__(name, original_bits_size)
        self.receiver_id = receiver_id
        self.debug = debug
        self.value_index = []
        self.reconstructed_states = []
        self.simulator = Execute(backend)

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
        
    def get_reconstructed_states(self):
        return self.reconstructed_states
        
    def decode_message(self, message, possible_states):
        for i, qc in enumerate(message):
            if i%100 == 0 and i != 0:
                print(f"Executed {i} bit operations")
            else:
                result = self.simulator.simulate(qc, self.axes[i])  # Execute the circuit and get one result as integer

                if self.axes[i] == 0:
                    if result == 0:
                        reconstructed_state = "|0>"
                    else:
                        reconstructed_state = "|1>"

                    self.reconstructed_states.append(reconstructed_state)
                    if self.debug:
                        print(f"Bob reconstructed state for qbit {i}: {reconstructed_state}, result was {result} for axes {self.axes[i]}")
                        print(f"Alice sent that the possible states were: {possible_states[i]}")

                    if self.check_orthogonality(possible_states[i], reconstructed_state):
                        self.values.append(1)   #it's 1 since Bob knows Alice sent diagonal basis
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
                        self.values.append(0)   #it's 0 since Bob knows Alice sent horizontal basis
                        self.value_index.append(i)
                    else:   #appending None to remember a non conclusive result
                        self.values.append(None)

                else:       #here Bob or Eve wrongly measured with horizontal basis
                    print(f"axes error in iteration {i}")
                    continue

        values_for_key = []
        for value in self.values:
            if value != None:
                values_for_key.append(value)

        self.key = ''.join(map(str, values_for_key))
        return self.value_index

    def decrypt(self, encrypted_message):
        if self.otp is not None and len(self.otp) >= len(encrypted_message):
            decrypted = [a ^ b for a, b in zip(encrypted_message, self.otp)]
            #then the part of the otp that as being used is deleted
            self.otp = self.otp[len(encrypted_message):]
            return bytes(decrypted)
        else:
            print("Error: OTP is shorter than the encrypted message or not set, The parties have to generate a new key")
            return None