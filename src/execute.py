#!/usr/bin/env python3

#class for running measurement, giving it back to caller

from qiskit import transpile
from qiskit_aer import AerSimulator
#from qiskit.providers.ibmq import IBMQFactory
from qiskit_ibm_runtime.fake_provider import FakeArmonkV2, FakeAthensV2, FakeBelemV2, FakeBogotaV2, FakeRomeV2, FakeCasablancaV2, FakeGuadalupeV2, FakeAlgiers, FakeAuckland, FakeCairoV2, FakeGeneva, FakeHanoiV2, FakeMumbaiV2, FakeBrisbane, FakeCusco, FakeKyoto, FakeTorino, FakeFez

class Execute:
    def __init__(self, backend_name):
        self.backend_name = backend_name
        self.simulator = None
        if self.backend_name == 'aer_simulator':
            self.simulator = AerSimulator()
        elif self.backend_name == 'fake_Armonk':
            self.simulator = FakeArmonkV2()
        elif self.backend_name == 'fake_Athens':
            self.simulator = FakeAthensV2()
        elif self.backend_name == 'fake_Belem':
            self.simulator = FakeBelemV2()
        elif self.backend_name == 'fake_Bogota':
            self.simulator = FakeBogotaV2()
        elif self.backend_name == 'fake_Rome':
            self.simulator = FakeRomeV2()
        elif self.backend_name == 'fake_Casablanca':
            self.simulator = FakeCasablancaV2()
        elif self.backend_name == 'fake_Guadalupe':
            self.simulator = FakeGuadalupeV2()
        elif self.backend_name == 'fake_Algiers':
            self.simulator = FakeAlgiers()
        elif self.backend_name == 'fake_Auckland':
            self.simulator = FakeAuckland()
        elif self.backend_name == 'fake_Cairo':
            self.simulator = FakeCairoV2()
        elif self.backend_name == 'fake_Geneva':
            self.simulator = FakeGeneva()
        elif self.backend_name == 'fake_Hanoi':
            self.simulator = FakeHanoiV2()
        elif self.backend_name == 'fake_Mumbai':
            self.simulator = FakeMumbaiV2()
        elif self.backend_name == 'fake_Brisbane':
            self.simulator = FakeBrisbane()
        elif self.backend_name == 'fake_Cusco':
            self.simulator = FakeCusco()
        elif self.backend_name == 'fake_Kyoto':
            self.simulator = FakeKyoto()
        elif self.backend_name == 'fake_Torino':
            self.simulator = FakeTorino()
        elif self.backend_name == 'fake_Fez':
            self.simulator = FakeFez()
        else:       #assuming a problem occurred, so we use the default aer simulator
            self.simulator = AerSimulator()
        

    def simulate(self, qc, axes):    
        qc.barrier()  # usage of barrier to prevent the qiskit transpiler from reordering or combining different parts of quantum circuit.
        if axes == 1:   #measure in Hadamard basis when axes is 1
            qc.h(0)
        qc.measure(0,0)     #measure qbit 0 in bit 0
        qc = transpile(qc, self.simulator)       # Compile circuits for the simulator
        result = self.simulator.run(qc, shots=1).result()
        count = dict(result.get_counts(0))  # Get the count of the measurement
        return int(list(count.keys())[0])        #only one shot, so we return the first element of the list as int
            
        