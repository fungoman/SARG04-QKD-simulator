#!/usr/bin/env python3

#This file is used to read the mutual information between an attacker and the genuine communicating parties for all attacks

import os
import sys
from numpy import mean

var_split_photons_mu_Rome = ["split_photons_mu_0_1_Rome", "split_photons_mu_0_3_Rome", "split_photons_mu_0_5_Rome", "split_photons_mu_1_Rome", "split_photons_mu_1_5_Rome", "split_photons_mu_2_Rome", "split_photons_mu_3_Rome", "split_photons_mu_5_Rome"]
var_split_photons_mu_Athens = ["split_photons_mu_0_1_Athens", "split_photons_mu_0_3_Athens", "split_photons_mu_0_5_Athens", "split_photons_mu_1_Athens", "split_photons_mu_1_5_Athens", "split_photons_mu_2_Athens", "split_photons_mu_3_Athens", "split_photons_mu_5_Athens"]
var_split_photons_mu_aer = ["split_photons_mu_0_1_aer", "split_photons_mu_0_3_aer", "split_photons_mu_0_5_aer", "split_photons_mu_1_aer", "split_photons_mu_1_5_aer", "split_photons_mu_2_aer", "split_photons_mu_3_aer","split_photons_mu_5_aer"]

var_information_gained_mu = ["information_gained_mu_0_1", "information_gained_mu_0_3", "information_gained_mu_0_5", "information_gained_mu_1", "information_gained_mu_1_5", "information_gained_mu_2", "information_gained_mu_3", "information_gained_mu_5"]

var_key_rate_mu_Rome = ["key_rate_mu_0_1_Rome", "key_rate_mu_0_3_Rome", "key_rate_mu_0_5_Rome", "key_rate_mu_1_Rome", "key_rate_mu_1_5_Rome", "key_rate_mu_2_Rome", "key_rate_mu_3_Rome", "key_rate_mu_5_Rome"]
var_key_rate_mu_Athens = ["key_rate_mu_0_1_Athens", "key_rate_mu_0_3_Athens", "key_rate_mu_0_5_Athens", "key_rate_mu_1_Athens", "key_rate_mu_1_5_Athens", "key_rate_mu_2_Athens", "key_rate_mu_3_Athens", "key_rate_mu_5_Athens"]
var_key_rate_mu_aer = ["key_rate_mu_0_1_aer", "key_rate_mu_0_3_aer", "key_rate_mu_0_5_aer", "key_rate_mu_1_aer", "key_rate_mu_1_5_aer", "key_rate_mu_2_aer", "key_rate_mu_3_aer", "key_rate_mu_5_aer"]

var_QBER_mu = ['QBER_mu_0_1', 'QBER_mu_0_3', 'QBER_mu_0_5', 'QBER_mu_1', 'QBER_mu_1_5', 'QBER_mu_2', 'QBER_mu_3', 'QBER_mu_5']

var_information_gained_p = ["information_gained_p_0_1024", "information_gained_p_0_1_1024", "information_gained_p_0_2_1024", "information_gained_p_0_3_1024", "information_gained_p_0_4_1024", "information_gained_p_0_5_1024", "information_gained_p_0_6_1024", "information_gained_p_0_7_1024", "information_gained_p_0_8_1024", "information_gained_p_0_9_1024", "information_gained_p_1_1024",
                            "information_gained_p_0_4096", "information_gained_p_0_1_4096", "information_gained_p_0_2_4096", "information_gained_p_0_3_4096", "information_gained_p_0_4_4096", "information_gained_p_0_5_4096", "information_gained_p_0_6_4096", "information_gained_p_0_7_4096", "information_gained_p_0_8_4096", "information_gained_p_0_9_4096", "information_gained_p_1_4096"]

var_key_rate_p = ["key_rate_p_0_1024", "key_rate_p_0_1_1024", "key_rate_p_0_2_1024", "key_rate_p_0_3_1024", "key_rate_p_0_4_1024", "key_rate_p_0_5_1024", "key_rate_p_0_6_1024", "key_rate_p_0_7_1024", "key_rate_p_0_8_1024", "key_rate_p_0_9_1024", "key_rate_p_1_1024", 
                  "key_rate_p_0_4096", "key_rate_p_0_1_4096", "key_rate_p_0_2_4096", "key_rate_p_0_3_4096", "key_rate_p_0_4_4096", "key_rate_p_0_5_4096", "key_rate_p_0_6_4096", "key_rate_p_0_7_4096", "key_rate_p_0_8_4096", "key_rate_p_0_9_4096", "key_rate_p_1_4096"]
var_QBER_p = ['p_0_1024', 'p_0_1_1024', 'p_0_2_1024', 'p_0_3_1024', 'p_0_4_1024', 'p_0_5_1024', 'p_0_6_1024', 'p_0_7_1024', 'p_0_8_1024', 'p_0_9_1024', 'p_1_1024',
              'p_0_4096', 'p_0_1_4096', 'p_0_2_4096', 'p_0_3_4096', 'p_0_4_4096', 'p_0_5_4096', 'p_0_6_4096', 'p_0_7_4096', 'p_0_8_4096', 'p_0_9_4096', 'p_1_4096']

var_QBER_NA = ["QBER_NA"]
var_key_rate_NA = ["key_rate_NA"]

def info_from_files(directories, type_of_attack, backend):
    number_of_split_photons_multi = []
    information_gained_ratio_multi = []
    key_rates_multi = []
    QBERS_multi = []

    for i, directory in enumerate(directories):
        number_of_split_photons = []
        information_gained_ratio = []
        key_rates = []
        QBERS = []
        if type_of_attack not in ["PNS", "IRA", "NA"]:
            print("Unknown attack")
            return
        print(f"Number of files in {directory}: {len(os.listdir(directory)) - 1}")
        for filename in os.listdir(directory):
            if filename == 'command.txt':
                continue
            if filename.endswith(".txt"):
                with open(os.path.join(directory, filename), 'r') as f:
                    for line in f:
                        if type_of_attack == "PNS":
                            if "Number of photons sent per pulse" in line:
                                photons_list = line.split("Number of photons sent per pulse: ")[-1]
                                photons_list = photons_list.strip()[1:-1]
                                photons_list = photons_list.split(", ")
                                #count the various elements in the list
                                count_double_photons = {}
                                for elem in photons_list:
                                    count_double_photons[elem] = count_double_photons.get(elem, 0) + 1
                                number_of_split_photons.append(count_double_photons["'2 or more'"])
                        if type_of_attack == "PNS" or type_of_attack == "IRA":
                            if "Eve is sure she obtained" in line:
                                info = line.split("Eve is sure she obtained ")[-1]
                                info = info.split(" bits Alice and Bob shared")[0]
                                info = info.split(" ")
                                eve_info = float(info[0])
                                alice_and_bob_info = float(info[-1])
                                information_gained_ratio.append(eve_info/alice_and_bob_info)

                        if "Derived key length is" in line: 
                            key_rate = float(line.split(" ")[-1])
                            key_rates.append(key_rate)
                        if "QBER" in line:
                            QBERS.append(float(line.split()[-1]))

        if type_of_attack == "PNS":
            number_of_split_photons_multi.append(number_of_split_photons)
        information_gained_ratio_multi.append(information_gained_ratio)    
        key_rates_multi.append(key_rates)
        QBERS_multi.append(QBERS)    

            
    if type_of_attack == "PNS":
        print("\n# Number of split photons")
        if backend == "Rome":
            try:
                for i in range(len(var_split_photons_mu_Rome)):
                    if len(number_of_split_photons_multi[i]) != 50:
                        print(f"# Warning: Expected 50 entries for {var_split_photons_mu_Rome[i]}, but got {len(number_of_split_photons_multi[i])}")
                    print(f"{var_split_photons_mu_Rome[i]} = {number_of_split_photons_multi[i]}")
            except IndexError:
                pass

        elif backend == "Athens":
            try:
                for i in range(len(var_split_photons_mu_Athens)):
                    if len(number_of_split_photons_multi[i]) != 50:
                        print(f"# Warning: Expected 50 entries for {var_split_photons_mu_Athens[i]}, but got {len(number_of_split_photons_multi[i])}")
                    print(f"{var_split_photons_mu_Athens[i]} = {number_of_split_photons_multi[i]}")
            except IndexError:
                pass
        elif backend == "AER":
            try:
                for i in range(len(var_split_photons_mu_aer)):
                    if len(number_of_split_photons_multi[i]) != 50:
                        print(f"# Warning: Expected 50 entries for {var_split_photons_mu_aer[i]}, but got {len(number_of_split_photons_multi[i])}")
                    print(f"{var_split_photons_mu_aer[i]} = {number_of_split_photons_multi[i]}")
            except IndexError:
                pass
        else:
            print("Error")
            exit(-1)

        try:
            print("\n# Number of information gained by the attacker")
            for i in range(len(var_information_gained_mu)):
                if len(information_gained_ratio_multi[i]) != 50:
                    print(f"# Warning: Expected 50 entries for {var_information_gained_mu[i]}, but got {len(information_gained_ratio_multi[i])}")
                print(f"{var_information_gained_mu[i]} = {information_gained_ratio_multi[i]}")
        except IndexError:
            pass

        print("\n# Key rates on key exchange")
        if backend == "Rome":
            try:
                for i in range(len(var_key_rate_mu_Rome)):
                    if len(key_rates_multi[i]) != 50:
                        print(f"# Warning: Expected 50 entries for {var_key_rate_mu_Rome[i]}, but got {len(key_rates_multi[i])}")
                    print(f"{var_key_rate_mu_Rome[i]} = {key_rates_multi[i]}")
            except IndexError:
                pass

        elif backend == "Athens":
            try:
                for i in range(len(var_key_rate_mu_Athens)):
                    if len(key_rates_multi[i]) != 50:
                        print(f"# Warning: Expected 50 entries for {var_key_rate_mu_Athens[i]}, but got {len(key_rates_multi[i])}")
                    print(f"{var_key_rate_mu_Athens[i]} = {key_rates_multi[i]}")
            except IndexError:
                pass
        elif backend == "AER":
            try:
                for i in range(len(var_key_rate_mu_aer)):
                    if len(key_rates_multi[i]) != 50:
                        print(f"# Warning: Expected 50 entries for {var_key_rate_mu_aer[i]}, but got {len(key_rates_multi[i])}")
                    print(f"{var_key_rate_mu_aer[i]} = {key_rates_multi[i]}")
            except IndexError:
                pass
        else:
            print("Error")
            exit(-1)

        try:
            print("\n# QBER of the transmission")
            for i in range(len(var_QBER_mu)):
                if len(QBERS_multi[i]) != 50:
                    print(f"# Warning: Expected 50 entries for {var_QBER_mu[i]}, but got {len(QBERS_multi[i])}")
                print(f"{var_QBER_mu[i]} = {QBERS_multi[i]}")
            print('\n')
        except IndexError:
            pass

    elif type_of_attack == "IRA":
        try:
            print("\n# Number of information gained by the attacker")
            for i in range(len(var_information_gained_p)):
                if len(information_gained_ratio_multi[i]) != 50:
                    print(f"# Warning: Expected 50 entries for {var_information_gained_p[i]}, but got {len(information_gained_ratio_multi[i])}")
                print(f"{var_information_gained_p[i]} = {information_gained_ratio_multi[i]}")
        except IndexError:
            pass

        try:
            print("\n# Key rates on key exchange")
            for i in range(len(var_key_rate_p)):
                if len(key_rates_multi[i]) != 50:
                    print(f"# Warning: Expected 50 entries for {var_key_rate_p[i]}, but got {len(key_rates_multi[i])}")
                print(f"{var_key_rate_p[i]} = {key_rates_multi[i]}")
        except IndexError:
            pass

        try:
            print("\n# QBER of the transmission")
            for i in range(len(var_QBER_p)):
                if len(QBERS_multi[i]) != 50:
                    print(f"# Warning: Expected 50 entries for {var_QBER_p[i]}, but got {len(QBERS_multi[i])}")
                print(f"{var_QBER_p[i]} = {QBERS_multi[i]}")
            print('\n')
        except IndexError:
            pass

    elif type_of_attack == "NA":
        try:
            print("\n# QBER of the transmission")
            for i in range(len(var_QBER_NA)):
                if len(QBERS_multi[i]) != 300:
                    print(f"# Warning: Expected 300 entries for {var_QBER_NA[i]}, but got {len(QBERS_multi[i])}")
                print(f"{var_QBER_NA[i]} = {QBERS_multi[i]}")
        except IndexError:
            pass

        try:
            print("\n# Key rates on key exchange")
            for i in range(len(var_key_rate_NA)):
                if len(key_rates_multi[i]) != 300:
                    print(f"# Warning: Expected 300 entries for {var_key_rate_NA[i]}, but got {len(key_rates_multi[i])}")
                print(f"{var_key_rate_NA[i]} = {key_rates_multi[i]}")
            print('\n')
        except IndexError:
            pass

    else:
        print("\n\nFatal error")


def val_from_files(dir_PNS, dir_IRA, dir_NA):
    #obtaining the average number of split photons for each mu value from the Belem experiment
    multi_qbits_obtained_avg = []
    validation_ig_PNS = []

    # validation informations for PNS
    for dir in dir_PNS:
        number_of_split_photons = []
        information_gained_ratio = []
        for filename in os.listdir(dir):
             if filename == 'command.txt':
                continue
             if filename.endswith(".txt"):
                with open(os.path.join(dir, filename), 'r') as f:
                    for line in f:
                        if "Number of photons sent per pulse" in line:
                            photons_list = line.split("Number of photons sent per pulse: ")[-1]
                            photons_list = photons_list.strip()[1:-1]
                            photons_list = photons_list.split(", ")
                            #count the various elements in the list
                            count_double_photons = {}
                            for elem in photons_list:
                                count_double_photons[elem] = count_double_photons.get(elem, 0) + 1
                            number_of_split_photons.append(count_double_photons["'2 or more'"])

                        if "Eve is sure she obtained" in line:
                                info = line.split("Eve is sure she obtained ")[-1]
                                info = info.split(" bits Alice and Bob shared")[0]
                                info = info.split(" ")
                                eve_info = float(info[0])
                                alice_and_bob_info = float(info[-1])
                                information_gained_ratio.append(eve_info/alice_and_bob_info)

        if len(number_of_split_photons) != 50:
            print(f"Validation files error for PNS at dir: \"{dir}\", files are not 50")
        #updating the average in multi_qbits_obtained_avg
        multi_qbits_obtained_avg.append(int(mean(number_of_split_photons)))
        validation_ig_PNS.append(float(mean(information_gained_ratio)))
    
    print("#Number of split qbits in photons")    
    print(f"multi_qbits_obtained_val_avg = {multi_qbits_obtained_avg}")
    print("\n#Eve validation info gained in PNS attack")    
    print(f"validation_ig_PNS = {[round(val, 4) for val in validation_ig_PNS]}")

    # validation for IRA, but fist getting QBER0
    for dir in dir_NA:
        QBERS = []
        key_rates = []
        for filename in os.listdir(dir):
             if filename == 'command.txt':
                continue
             if filename.endswith(".txt"):
                with open(os.path.join(dir, filename), 'r') as f:
                    for line in f:
                        if "QBER" in line:
                            QBERS.append(float(line.split()[-1]))
                        if "Derived key length is" in line: 
                            key_rate = float(line.split(" ")[-1])
                            key_rates.append(key_rate)

    if len(QBERS) != 300:
        print("missing files from NA directories")                    
    QBER0 = float(mean(QBERS))
    key_rate0 = float(mean(key_rates))
    
    print("\n#QBER0_val and key_rate0_val of the transmission:")    
    print(f"QBER0_val = {round(QBER0, 4)}") 
    print(f"key_rate0_val = {round(key_rate0, 4)}")

    # Taking the values for IRA about QBER, Key rate and information gained by the attacker
    info_gained_val_avg = []
    key_rates_IRA_avg = []
    QBER_IRA_avg = []
    for dir in dir_IRA:
        information_gained_ratio = []
        key_rates = []
        QBERS = []
        for filename in os.listdir(dir):
            if filename == 'command.txt':
                continue
            if filename.endswith(".txt"):
                with open(os.path.join(dir, filename), 'r') as f:
                    for line in f:
                        if "Eve is sure she obtained" in line:
                            info = line.split("Eve is sure she obtained ")[-1]
                            info = info.split(" bits Alice and Bob shared")[0]
                            info = info.split(" ")
                            eve_info = float(info[0])
                            alice_and_bob_info = float(info[-1])
                            information_gained_ratio.append(eve_info/alice_and_bob_info)
                        if "Derived key length is" in line: 
                            key_rate = float(line.split(" ")[-1])
                            key_rates.append(key_rate)
                        if "QBER" in line:
                            QBERS.append(float(line.split()[-1]))

        if len(information_gained_ratio) != 50 or len(key_rates) != 50 or len(QBERS) != 50:
            print(f"Missing files from dir: {dir}")
        info_gained_val_avg.append(float(mean(information_gained_ratio)))
        key_rates_IRA_avg.append(float(mean(key_rates)))
        QBER_IRA_avg.append(float(mean(QBERS)))

    print(f"\n# validation for IRA")
    print(f"info_gained_val_avg = {info_gained_val_avg}")
    print(f"key_rates_IRA_val_avg = {key_rates_IRA_avg}")
    print(f"QBER_IRA_val_avg = {QBER_IRA_avg}")


if __name__ == "__main__":
    directories_Rome_PNS = [
                      '../results/PNS_attack_mu_change/fake_Rome/mu_0_1',
                      '../results/PNS_attack_mu_change/fake_Rome/mu_0_3',
                      '../results/PNS_attack_mu_change/fake_Rome/mu_0_5',
                      '../results/PNS_attack_mu_change/fake_Rome/mu_1',
                      '../results/PNS_attack_mu_change/fake_Rome/mu_1_5',
                      '../results/PNS_attack_mu_change/fake_Rome/mu_2',
                      '../results/PNS_attack_mu_change/fake_Rome/mu_3',
                      '../results/PNS_attack_mu_change/fake_Rome/mu_5',
                ]

    directories_Athens_PNS = [
                      '../results/PNS_attack_mu_change/fake_Athens/mu_0_1',
                      '../results/PNS_attack_mu_change/fake_Athens/mu_0_3',
                      '../results/PNS_attack_mu_change/fake_Athens/mu_0_5',
                      '../results/PNS_attack_mu_change/fake_Athens/mu_1',
                      '../results/PNS_attack_mu_change/fake_Athens/mu_1_5',
                      '../results/PNS_attack_mu_change/fake_Athens/mu_2',
                      '../results/PNS_attack_mu_change/fake_Athens/mu_3',
                      '../results/PNS_attack_mu_change/fake_Athens/mu_5',
                ]
    directories_AER_PNS = [
                      '../results/PNS_attack_mu_change/aer_simulator/mu_0_1',
                      '../results/PNS_attack_mu_change/aer_simulator/mu_0_3',
                      '../results/PNS_attack_mu_change/aer_simulator/mu_0_5',
                      '../results/PNS_attack_mu_change/aer_simulator/mu_1',
                      '../results/PNS_attack_mu_change/aer_simulator/mu_1_5',
                      '../results/PNS_attack_mu_change/aer_simulator/mu_2',
                      '../results/PNS_attack_mu_change/aer_simulator/mu_3',
                      '../results/PNS_attack_mu_change/aer_simulator/mu_5',
                ]
    #opening any file for each directory in directories_Rome_IRA for reaqding values provided by Intercept Resend Attack
    directories_Rome_IRA = [
                      '../results/Intercept_resend_attack_p_change/fake_Rome/1024/p_0',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/1024/p_0_1',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/1024/p_0_2',  
                      '../results/Intercept_resend_attack_p_change/fake_Rome/1024/p_0_3',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/1024/p_0_4',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/1024/p_0_5',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/1024/p_0_6',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/1024/p_0_7',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/1024/p_0_8',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/1024/p_0_9',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/1024/p_1',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/4096/p_0',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/4096/p_0_1',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/4096/p_0_2',  
                      '../results/Intercept_resend_attack_p_change/fake_Rome/4096/p_0_3',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/4096/p_0_4',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/4096/p_0_5',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/4096/p_0_6',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/4096/p_0_7',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/4096/p_0_8',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/4096/p_0_9',
                      '../results/Intercept_resend_attack_p_change/fake_Rome/4096/p_1',
                ]

    directories_Athens_IRA = [
                      '../results/Intercept_resend_attack_p_change/fake_Athens/1024/p_0',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/1024/p_0_1',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/1024/p_0_2',  
                      '../results/Intercept_resend_attack_p_change/fake_Athens/1024/p_0_3',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/1024/p_0_4',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/1024/p_0_5',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/1024/p_0_6',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/1024/p_0_7',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/1024/p_0_8',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/1024/p_0_9',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/1024/p_1',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/4096/p_0',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/4096/p_0_1',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/4096/p_0_2',  
                      '../results/Intercept_resend_attack_p_change/fake_Athens/4096/p_0_3',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/4096/p_0_4',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/4096/p_0_5',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/4096/p_0_6',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/4096/p_0_7',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/4096/p_0_8',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/4096/p_0_9',
                      '../results/Intercept_resend_attack_p_change/fake_Athens/4096/p_1',
                ]

    directories_AER_IRA = [
                      '../results/Intercept_resend_attack_p_change/aer_simulator/1024/p_0',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/1024/p_0_1',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/1024/p_0_2',  
                      '../results/Intercept_resend_attack_p_change/aer_simulator/1024/p_0_3',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/1024/p_0_4',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/1024/p_0_5',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/1024/p_0_6',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/1024/p_0_7',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/1024/p_0_8',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/1024/p_0_9',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/1024/p_1',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/4096/p_0',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/4096/p_0_1',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/4096/p_0_2',  
                      '../results/Intercept_resend_attack_p_change/aer_simulator/4096/p_0_3',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/4096/p_0_4',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/4096/p_0_5',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/4096/p_0_6',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/4096/p_0_7',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/4096/p_0_8',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/4096/p_0_9',
                      '../results/Intercept_resend_attack_p_change/aer_simulator/4096/p_1',
                ]

    directories_Rome_NA = ['../results/No_attacks/fake_Rome']
    directories_Athens_NA = ['../results/No_attacks/fake_Athens']
    directories_AER_NA = ['../results/No_attacks/aer_simulator']

    directories_validation_PNS = ['../results/PNS_attack_mu_change/validation_Belem/mu_0_1',
                          '../results/PNS_attack_mu_change/validation_Belem/mu_0_3',
                          '../results/PNS_attack_mu_change/validation_Belem/mu_0_5',
                          '../results/PNS_attack_mu_change/validation_Belem/mu_1',
                          '../results/PNS_attack_mu_change/validation_Belem/mu_1_5',
                          '../results/PNS_attack_mu_change/validation_Belem/mu_2',
                          '../results/PNS_attack_mu_change/validation_Belem/mu_3',
                          '../results/PNS_attack_mu_change/validation_Belem/mu_5'
                        ]
    
    directories_validation_IRA = ['../results/Intercept_resend_attack_p_change/validation_Belem_4096/p_0',
                            '../results/Intercept_resend_attack_p_change/validation_Belem_4096/p_0_1',
                            '../results/Intercept_resend_attack_p_change/validation_Belem_4096/p_0_2',  
                            '../results/Intercept_resend_attack_p_change/validation_Belem_4096/p_0_3',
                            '../results/Intercept_resend_attack_p_change/validation_Belem_4096/p_0_4',
                            '../results/Intercept_resend_attack_p_change/validation_Belem_4096/p_0_5',
                            '../results/Intercept_resend_attack_p_change/validation_Belem_4096/p_0_6',
                            '../results/Intercept_resend_attack_p_change/validation_Belem_4096/p_0_7',
                            '../results/Intercept_resend_attack_p_change/validation_Belem_4096/p_0_8',
                            '../results/Intercept_resend_attack_p_change/validation_Belem_4096/p_0_9',
                            '../results/Intercept_resend_attack_p_change/validation_Belem_4096/p_1'
                        ]
    
    directories_validation_NA = ['../results/No_attacks/validation_Belem']

    if len(sys.argv) != 3:
        print("Pass one of the following parameters to the script:")
        print("1) PNS Rome")
        print("2) PNS Athens")
        print("3) PNS AER")
        print("4) IRA Rome")
        print("5) IRA Athens")
        print("6) IRA AER")
        print("7) NA Rome")
        print("8) NA Athens")
        print("9) NA AER")
        print("10) attacks validation")

    else:
        if "PNS" == sys.argv[1] and "Rome" == sys.argv[2]:
            print("Going to Rome PNS\n")
            info_from_files(directories_Rome_PNS, "PNS", "Rome")
        elif "PNS" == sys.argv[1] and "Athens" == sys.argv[2]:
            print("Going to Athens PNS\n")
            info_from_files(directories_Athens_PNS, "PNS", "Athens")
        elif "PNS" == sys.argv[1] and "AER" == sys.argv[2]:
            print("Going to AER PNS\n")
            info_from_files(directories_AER_PNS, "PNS", "AER")
        elif "IRA" == sys.argv[1] and "Rome" == sys.argv[2]:
            print("Going to Rome IRA\n")
            info_from_files(directories_Rome_IRA, "IRA", "Rome")
        elif "IRA" == sys.argv[1] and "Athens" == sys.argv[2]:
            print("Going to Athens IRA\n")
            info_from_files(directories_Athens_IRA, "IRA", "Athens")
        elif "IRA" == sys.argv[1] and "AER" == sys.argv[2]:
            print("Going to AER IRA\n")
            info_from_files(directories_AER_IRA, "IRA", "AER")
        elif "NA" == sys.argv[1] and "Rome" == sys.argv[2]:
            print("Going to Rome NA\n")
            info_from_files(directories_Rome_NA, "NA", "Rome")
        elif "NA" == sys.argv[1] and "Athens" == sys.argv[2]:
            print("Going to Athens NA\n")
            info_from_files(directories_Athens_NA, "NA", "Athens")
        elif "NA" == sys.argv[1] and "AER" == sys.argv[2]:
            info_from_files(directories_AER_NA, "NA", "AER")
        elif "attacks" == sys.argv[1] and "validation" == sys.argv[2]:
            print("Going to Validation attacks\n")
            val_from_files(directories_validation_PNS, directories_validation_IRA, directories_validation_NA)

        else:
            print("Pass one of the following parameters to the script:")
            print("1) PNS Rome")
            print("2) PNS Athens")
            print("3) PNS AER")
            print("4) IRA Rome")
            print("5) IRA Athens")
            print("6) IRA AER")
            print("7) NA Rome")
            print("8) NA Athens")
            print("9) NA AER")
            print("10) attacks validation")
