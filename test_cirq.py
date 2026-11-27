import cirq
q = cirq.LineQubit(0)
circuit = cirq.Circuit(cirq.X(q)**0.5, cirq.measure(q, key='m'))
print(circuit)
sim = cirq.Simulator()
print(sim.run(circuit, repetitions=5))
