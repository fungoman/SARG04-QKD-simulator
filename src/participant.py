#!/usr/bin/env python3

#participant entity class in SARG04 implementation (it is used to derive sender, receiver and attacker classes)

from numpy.random import randint
from abc import ABC, abstractmethod     #declaring metaclass in python3 since I use python3 to run the code
from hashlib import sha3_512

class Participant(ABC):
    @abstractmethod
    def __init__(self, name='', original_bits_size=0):
        self.name = name        #like Alice or Bob, or else
        self.original_bits_size = original_bits_size    #original size of the message (qbit delivered and received)
        self.key = b""          #The sifted key of the participant
        self.values = []        # The values of the participant, so 0 or 1
        self.axes = None        # To choose the basis for encoding -> 0 computational basis and 1 Hadamard basis
        self.otp = b""          # The secure otp derived from key used for encryption
        self.block_size = 128   # The size of the block to derive the otp, it can be changed if needed

    def set_axes(self, axes=None):
        if axes == None:
            self.axes = list(randint(2, size=self.original_bits_size))
        else:
            self.axes = axes

    def get_key(self):
        return self.key

    def get_values(self):
        return self.values
    
    def get_axes(self):
        return self.axes

    def get_otp(self):
        return self.otp

    def check_sifted(self, shared_sifted_key):
        return shared_sifted_key == self.key[:len(shared_sifted_key)]

    def get_part_sifted(self):
        #to get half of the sifted key, so the part that will be sent to the other participant
        return self.key[:len(self.key)//2]
        
    def clean_shared_sifted(self):
        half_key_len = len(self.key) // 2
        self.key = self.key[half_key_len:]  #clean the first half of the key, so the shared part


    #to create functions for otp creation
    def derive_key(self):
        divided_key = []
        if len(self.key) < self.block_size:
            print(f"For {self.name} a safe key cannot be derived, try to increase qubit sent")
        else:
            while len(self.key) >= self.block_size: 
            #we take the first 100 bits from the key and we proceed like that until we have less than 100 bits remained, that we can not use:
                if len(self.key) - self.block_size < self.block_size:
                    #if the remaining of next block is less than 100 bits, we take all the remaining bits in that block
                    divided_key.append(self.key)
                else:
                    divided_key.append(self.key[:self.block_size])
                #we remove the first 100 bits from the key in both cases, given that in next iteration will end if first case was true
                self.key = self.key[self.block_size:]
            self.key = b""  #clean the key after deriving the otp
            # From list of bits to bitstring 
            for elem in divided_key:
                bitstring = ''.join(str(bit) for bit in elem)
                #To divide the bits in blocks of 8 bit to generate the byte
                byte_value = int(bitstring, 2).to_bytes((len(bitstring) + 7) // 8, byteorder='big')    
                try:
                    self.otp += sha3_512(byte_value).digest()  #using sha3 512 to expand the key
                except Exception as e:
                    print(f"Error deriving OTP for {self.name}: {e}")
                    self.otp = b""