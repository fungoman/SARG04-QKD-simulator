#!/usr/bin/env python3

#in this file we have the actual implementation of the SARG04 algorithm

from sender import Sender
from receiver import Receiver
from attacker import Attacker
from time import strftime
from numpy.random import random

class SARG04Algorithm:
    def generateKey(self, original_bits_size, debug, interactive_mode, backend, alice, bob, interception_density, dir='../results/', mu=0.1, attack_alg=True):
        alice.set_values()      #to set random bit to encode
        alice.set_axes()        #to set random basis
        values_to_print_alice = [int(i) for i in alice.get_values()]
        axes_to_print_alice = [int(i) for i in alice.get_axes()]
        if debug:
            print(f"Random values sequence: {values_to_print_alice}")
            print(f"Random axes sequence: {axes_to_print_alice}")
            print("-----------------------------------------------------------------")

        if not interactive_mode:
            timestamp = strftime('%Y%m%d_%H%M%S')
            print(f"Operation started at: {strftime('%Y-%m-%d %H:%M:%S')}")
            try:
                with open(f'{dir}sarg04_output_{backend}_{original_bits_size}_{timestamp}.txt', 'w') as f:
                    f.write(f"Starting execution at: {strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                    f.write(f"Interseption density: {interception_density}\n")
                    f.write(f"Chosen backend for this execution: {backend}\n")
                    f.write(f"Number of qbits to send: {original_bits_size}\n")
                    f.write(f"mu: {mu}\n\n")
                    f.write(f"Alice's values: {values_to_print_alice}\n")
                    f.write(f"Alice's axes: {axes_to_print_alice}\n")
            except FileNotFoundError:
                print(f"Error: Directory {dir} does not exist, please create it before running the algorithm or choose another directory.")
                exit(-1)
        
        message, multi_photons = alice.get_encoded_message_for_key(mu)  #to send the encoded random string
        possible_states = alice.get_possible_states_string()   #to send the possible states to let Bob reconstruct the message.

        #for PNS attack simulation:
        if attack_alg:
            #initializing a possible eavesdropper Eve
            eve = Attacker('Eve', original_bits_size, debug, backend, receiver_id=1)
            eve.set_axes()
            if interception_density == 0:       #assuming that Eve carries only one attack at a time
                #We assume that possible_states has been taken after Bob has received ALL qbits, since Alice waits for Bob to receive every information
                eve.decode_message(multi_photons, possible_states)        #variable for Eve for correctly decoded photons with PNS
                multi_photons_print = []
                for elem in multi_photons:
                    if elem == None:
                        multi_photons_print.append("1")
                    else:
                        multi_photons_print.append("2 or more")
                if debug:
                    #print(f"Eve's reconstructed states: {eve.get_reconstructed_states()}\n")
                    print(f"Eve's sifted key: {eve.get_key()}")
                    
                if not interactive_mode:
                    try:
                        with open(f'{dir}sarg04_output_{backend}_{original_bits_size}_{timestamp}.txt', 'a') as f:
                            f.write(f"\nNumber of photons sent per pulse: {multi_photons_print}\n")
                    except FileNotFoundError:
                        print(f"Error: Directory {dir} does not exist, please create it before running the algorithm or choose another directory.")
                        exit(-1)

            # for intercept resend attack simulation
            elif interception_density != 0: 
                #initializing all Eve's values to None:
                eve.values = [None]*original_bits_size
                # Here Eve is both the sender and the receiver, so she can intercept the message and resend it to Bob
                for i in range(len(message)):
                    # We assume that Eve intercepts with a certain probability only some qbits, not all together
                    # Here Eve do not have possible_states, since it is sent after Bob has received all qbits, so she randomly measure and
                    # encode. This introduces a lot of errors that let the 2 communicating parties to detect the attacker

                    if random() < interception_density:     #random of numpy.random that returns a float in interval [0, 1]
                        #Eve intercepts the message and resends it to Bob
                        message[i] = eve.intercept_and_resend(message[i], i)
            else:
                exit(-1)       

        if debug:
            print("Bob:")
        bob.set_axes()
        common_values_index = bob.decode_message(message, possible_states)
        if not interactive_mode:
            with open(f'{dir}sarg04_output_{backend}_{original_bits_size}_{timestamp}.txt', 'a') as f:
                f.write(f"Alice's possible states: {possible_states}\n\n")
                axes_to_print_bob = [int(i) for i in bob.get_axes()]
                f.write(f"Bob's axes: {axes_to_print_bob}\n")
                f.write(f"Bob's reconstructed states: {bob.get_reconstructed_states()}\n\n")
                if attack_alg:
                    axes_to_print_eve = [int(i) for i in eve.get_axes()]
                    f.write(f"Eve's axes: {axes_to_print_eve}\n")

        ###### Bob Sent to Alice the indexes of correctly reconstructed states, so also Eve knows them ##########
        # Here Alice derives the key from the indexes of correctly reconstructed states from Bob
        alice.derive_common_val(common_values_index)
        if attack_alg:
            # Then after having finished intercepting and resending, by looking at the values Bob decoded Eve derived the sifted key
            eve_common_values = eve.derive_common_val(common_values_index)      #Eve also derives the common values, but she does not know the basis of Bob, so she is not sure if her key is correct
            # When in PNS attack, Eve knows she cannot gain all the information, but she calculate the number of correctly decoded information later
        if not interactive_mode:
            with open(f'{dir}sarg04_output_{backend}_{original_bits_size}_{timestamp}.txt', 'a') as f:
                f.write(f"Bob's sifted key:\t{bob.get_key()}\n")
                f.write(f"Alice's sifted key:\t{alice.get_key()}\n")
                if attack_alg:
                    f.write(f"Eve's sifted key:\t{eve.get_key()}\n")

        #from the length of common_values_index we can derive the number of successful cases:
        len_key = len(common_values_index)
        #Then we expect that, ideally with QBER = 0, the key length would be 1/4 of the total bits sent
        if len_key < 0.25*original_bits_size:
            quantifier = "less than"
        elif len_key == 0.25*original_bits_size:
            quantifier = "exactly as"
        else:
            quantifier = "more than"

        # Now Alice and Bob share a part of the key that they will not use to calculate the QBER
        # The assumption is the following: if they do not find any problems in the shared key, then no problems are in the hidden key
        # which is not always true
        # Alice sends half of the key to Bob
        half_alice_key = alice.get_part_sifted()
        #Bob receives the key and checks if it is the same as his
        bob.check_sifted(half_alice_key)

        # The same from Bob to Alice
        half_bob_key = bob.get_part_sifted()
        alice.check_sifted(half_bob_key)

        #clean the shared part to prevent the use of it
        alice.clean_shared_sifted()
        bob.clean_shared_sifted()

        #here Eve continues her attacks to understand if she gained some information by looking at the half part Alice and Bob exchanged
        if attack_alg:
            if len(eve_common_values) != 0:
                mutual_information = eve.get_mutual_info(half_alice_key, half_bob_key, common_values_index, eve_common_values)
                print(f"Eve is sure she had {mutual_information} correctly decoded qbits on half shared key out of "
                    f"total {len(half_alice_key)} bits Alice and Bob shared")

                if not interactive_mode:
                    with open(f'{dir}sarg04_output_{backend}_{original_bits_size}_{timestamp}.txt', 'a') as f:
                        attack = "PNS" if interception_density == 0 else "Intercept Resend"
                        f.write(f"Eve is sure she obtained {mutual_information} correctly decoded qbits information with the {attack} attack out of total {len(half_alice_key)} bits Alice and Bob shared\n")
        #Then we assume that this step is performed by both Alice and Bob:
        QBER = self.calculateQBER(half_alice_key, half_bob_key)
        if debug:
            print(f"Derived key length is {quantifier} expected, with rate {len_key/original_bits_size}")
            print(f"QBER: {QBER}")

        if interactive_mode:
        #deriving a key with privacy amplification and expansion only in interactive mode, since does below are steps outside the sarg04_algorithm. 
        # They are shown just to provide an understanding to user that actively interact with the simulator:
        #My idea is to expand the key with sha3 512, like from 128 bits to 512 bits, then using the hash value as otp 
        #In this case we have to pay attention:
        #   1)  The derived OTP can only be used once, when used it should be cleaned in both parties.
        #   2)  If the key lenght is not sufficient for encrypting the message, new keys have to be generated and expanded with privacy amplification
        #   3)  Eve has to know ALL the bits sent, otherwise she cannot reconstruct the key
        # Normally the bit size in input can be of any length, but in this case I want to be sure that at least 128 bits have been generated to reduce
        # possible collisions given by small repeating sequences (because it is more probable to obtain the same strings if length is less...)

            #These tasks, namely information reconciliation and privacy amplification, are executed over the classical channel and constitute the
            #classical post-processing phase. Ultimately, after this process, Alice and Bob either possess a genuinely secret key or
            #nothing at all if Eve’s gained information is too significant.
            if debug:
                print(f"Alice sacrified: {half_alice_key}")
                print(f"Bob sacrified: {half_bob_key}")
                print(f"remaining Alice's key: {alice.get_key()}")
                print(f"remaining Bob's key: {bob.get_key()}")

            if QBER <= 0.11:
                alice.derive_key()
                bob.derive_key()
                print(f"OTP length: {len(alice.get_otp())}")
                if debug:
                    print("derived Otps:")
                    print(f"OTP of Alice: {alice.get_otp().hex()}")
                    print(f"OTP of Bob: {bob.get_otp().hex()}")

        if not interactive_mode:
            with open(f'{dir}sarg04_output_{backend}_{original_bits_size}_{timestamp}.txt', 'a') as f:
                f.write(f"\nDerived key length is {quantifier} expected, with rate {len_key/original_bits_size}\n")
                f.write(f"QBER: {QBER}\n\n")
                f.write(f"Final derived key for Alice: {alice.get_key()}\n")
                f.write(f"Final derived key for Bob:\t {bob.get_key()}\n")
                if alice.get_key() == bob.get_key() and QBER > 0:
                    f.write("Remained key match, error correction was successful\n")
                elif alice.get_key() == bob.get_key() and QBER == 0:
                    f.write("Remained key match, no errors detected\n")
                else:
                    f.write("Remained key do not match, error correction was not successful\n")                
                f.write("\nExecution finished at: " + strftime('%Y-%m-%d %H:%M:%S') + "\n")

            print(f"Execution finished at: {strftime('%Y-%m-%d %H:%M:%S')}\n")
        return QBER


    def calculateQBER(self, alice_part, bob_part):
        # If alice and Bob have the same axes and bob derived a key, then we have a system error during measurement
        counter = 0
        length_sifted = len(alice_part)
        if length_sifted == 0:
            return 0
        else:
            for i in range(length_sifted):
                if alice_part[i] != bob_part[i]:
                    counter += 1
            return counter/length_sifted


    def run(self, backend, original_bits_size, debug, interactive_mode, interception_density, dir, mu, attack_alg):
        alice = Sender('Alice', original_bits_size, debug)
        bob = Receiver('Bob', original_bits_size, debug, backend, receiver_id=0)
        QBER = self.generateKey(original_bits_size, debug, interactive_mode, backend, alice, bob, interception_density, dir, mu, attack_alg)

        #printing the key exchange only if interactiove mode is enabled
        if QBER > 0.11:     
            print("-----------------------------------------------------------------")
            print(f"QBER is {QBER}, which is too high, there might be a man in the middle")
            print("-----------------------------------------------------------------")

            if interactive_mode:
                print("Since the connection is not secure, Alice and Bob aborted the connection.")
                print("\nAlgorithm round finished, bringing you back to main menu")

        elif interactive_mode:
            print(f"QBER is {QBER}, which means the connection is secure")
            message_alice = b"Hey Bob, thanks for letting me write you"      #message encrypted correctly since otp derived from one block is 512 bit, i.e. 64 bytes
            print(f"Alice is sending the message: {str(message_alice)}")
            alice_encrypted_message = alice.encrypt(message_alice)
            if alice_encrypted_message is None:
                print("Error: Encryption went wrong, the parties have to generate a new key")
            else:
                bob_decrypted_message = bob.decrypt(alice_encrypted_message)

                if bob_decrypted_message != message_alice:
                    print("Undetected errors in hidden key part")
                else:
                    print("-----------------------------------------------------------------" \
                    "\nBob decrypted message: " + str(bob_decrypted_message)
                    + "\n-----------------------------------------------------------------")
            print("\nAlgorithm round finished, bringing you back to main menu")