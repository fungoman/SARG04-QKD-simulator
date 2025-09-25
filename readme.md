# General informations
This is the thesis project for my Master's degree in Cybersecurity at Unipi University during Academic year 2024/2025. 
The objective of the thesis is to implement the SARG04 QKD protocol, quantifying its security and see how it can protect itself from some attacks, such as Photon Number Splitting attack and Intercept Resend attack.

# Repository structure
* `src/sarg04.py`, is the file where the main class of SARG04 is; it is used to start and set some exchanging parameters.
* `src/sarg04_algorithm.py` is the file where the actual SARG04 protocol is implemented, with all the exchanges between two participant and a possible eavesdropper.
* `src/participant.py` is the file where an abstract class (called Participant) of a participant entity, from which Sender, Receiver and Attacker classes are derived, is implemented.
* `src/sender.py` implements the Sender class of SARG04, which act as a simulated user that initialize the key exchange.
* `src/receiver.py` code implements Receiver class, which simulates a receiver that, after having obtained the message in qbits form, tries to decode the information.
* `src/attacker.py` implements a passive and an active attacker. It has all methods for being both sender and receiver (in a particular way).
* `src/execute.py` is the quantum execution manager that executes all quantum calculations.
* `helper_codes/various_infos_from_files.py` helps to read the various outputs from all the simulation output.
* `helper_codes/validation.py` is where the simulations output and the formula derived in this thesis are tested and validated.
* `graph_plotter.ipynb` is used to draw images that I needed with matplotlib, since my python execution environment was linux shell.
* `images` is the folder used to store the graphs of results from PNS and Intercept Resend attacks.
* `results` is the directory where non interactive results of the simulations are saved.

# Installation
To install the simulator cd in a directory you want to download and execute:
```bash
git clone https://github.com/fungoman/SARG04-QKD-simulator.git
cd SARG04-QKD-simulator/
```
Creating a Virtual environment is strongly recommended. In this case a virtual environment where his directory is called "venv" is created and activated. If you do not want to use virtual environments, just skip the next code snippet.
```bash
python3 -m venv venv
source venv/bin/activate
```
Finally, execute the following command to install the packages to let the simulator run:
```bash
pip install -r requirements.txt
```

# Usage
After having activated your virtual environment, you can use the simulator by running:
```bash
python3 src/sarg04.py [options]
```
The options you can provide are:
* None  -> Simulator is started in interactive mode, where you set the parameter in the terminal by hand;
* `-h`  -> To see the usage of the simulator;
* `-b <backend_name>`   -> to tell the script what backend to use.
* `-s <message_size>`   -> to specify the number of qbits to send.
* `-r <repeat_time>`    -> to repeat the simulation.
* `-i <inter_density>`  -> to specify the interception density. The number has to be between 0 and 1, where 0 means an attacker will not intercept any photon and one means that all photons are intercepted by the attacker.
* `-m <mean_photon_per_pulse>` -> to specify the mean photon pulse for Poisson distribution of sender's weak laser pulse. 
* `-d <directory_name>` -> to specify the directory where the results have to be saved.
* `-NA`     -> to specify No Attacks, so to have the basic information the two communicating parties are exchanging.

### Please note
* when you pass parameters you have to provide both `-b` and `-s` options and the script will automatically execute. All the results will be saved in results directory as default. `-r`, `-i`, `-m` and `-d` are not strictly necessary and, if omitted, their default values are 1 and 0 respectively.
* In the simulator Photon Number Splitting attack is carried out when the interseption density is equal to zero, since we assume the attacker is just passive. On the other end, when the attacker tries to intercept the photon, he becomes active and does not look for other photons in the pulse. So, if you pass both `-i` and `-m`, even if mu is set, it is not considered.
* A `command.txt` file is added for each subdirectory in results main directory to let you understand the command that led to the creation of the files.

## Usage examples
```bash
python3 sarg04.py -s 10000 -b aer_simulator
```
or if you want to simulate with same qbit number and simulator a certain number of times:
```bash
python3 sarg04.py -s 10000 -b aer_simulator -r 3
```
or if you want to simulate with an interception density of 20%:
```bash
python3 sarg04.py -s 10000 -b aer_simulator -i 0.2
```

### Some commands together example
```bash
python3 sarg04.py -b fake_Rome -s 1024 -d ../results/fake_Rome/1024/result_fake_Rome_p_0.9_1024/ -r 50 -i 0.9 -m 2
```
The above command:
* Executes in fake_Rome Backend;
* Sends 1024 qbits;
* Saves the result in `../results/fake_Rome/1024/result_fake_Rome_p_0.9_1024/` directory;
* Runs the simulation 50 times;
* Sets the interseption density to 90%;
* Sets the mean photon per pulse to 2.

# References: 
* https://qiskit.github.io/qiskit-aer/tutorials/2_device_noise_simulation.html
* https://docs.quantum.ibm.com/api/qiskit-ibm-runtime/fake-provider