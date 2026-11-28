<div align="center">

# Cirq Playground

**A lightweight Python workspace for constructing, simulating, and analyzing quantum circuits using Google's Cirq framework.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Cirq](https://img.shields.io/badge/Google-Cirq-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://quantumai.google/cirq)
[![Simulation](https://img.shields.io/badge/Engine-Statevector%20Simulator-0F9D58?style=for-the-badge)](#experiment-breakdown)
[![Status](https://img.shields.io/badge/Status-Active%20Sandbox-F4B400?style=for-the-badge)](#learning-roadmap)

<p>
  <a href="#overview">Overview</a> &nbsp;&bull;&nbsp;
  <a href="#architecture--stack">Architecture</a> &nbsp;&bull;&nbsp;
  <a href="#repository-structure">Repository Layout</a> &nbsp;&bull;&nbsp;
  <a href="#installation--setup">Installation</a> &nbsp;&bull;&nbsp;
  <a href="#experiment-breakdown">Experiment & Theory</a> &nbsp;&bull;&nbsp;
  <a href="#learning-roadmap">Roadmap</a>
</p>

</div>

---

## Overview

This repository provides a clean, modular experimental environment for exploring quantum computing workflows with **Cirq**, Google's open-source Python framework for writing, manipulating, and simulating quantum circuits on noisy intermediate-scale quantum (NISQ) architectures.

> [!NOTE]
> **Project Scope:** The repository currently implements a foundational single-qubit rotation and sampling experiment (`test_cirq.py`) alongside the upstream `Cirq-main/` source and reference tree. Multi-qubit entanglement protocols, noise modeling, and variational algorithms are outlined as structured milestones in the [Learning Roadmap](#learning-roadmap).

---

## Architecture & Stack

| Component | Technology | Role & Responsibility |
| :--- | :--- | :--- |
| **Core Language** | `Python 3.11+` | Experiment orchestration, type-safe scripting, and execution |
| **Quantum SDK** | `Cirq` | Qubit grid allocation, gate synthesis, and circuit topology |
| **Simulation Engine** | `cirq.Simulator` | Exact local statevector evolution and Monte Carlo shot sampling |
| **Reference Source** | `Cirq-main/` | Upstream source code and internal module documentation |

---

## Repository Structure

```text
Cirq-playground/
├── Cirq-main/          # Upstream Cirq source tree and reference documentation
├── venv/               # Local Python virtual environment (excluded from Git)
├── .gitignore          # Standard Python and environment ignore rules
├── test_cirq.py        # Single-qubit X^0.5 superposition and sampling script
└── README.md           # Project documentation and theoretical notes
```

---

## Installation & Setup

Ensure **Python 3.11 or later** is installed on your machine before initializing the workspace.

### 1. Clone the Repository

```bash
git clone https://github.com/LaavKush/Cirq-playground.git
cd Cirq-playground
```

### 2. Initialize a Virtual Environment

<details>
<summary><b>Linux / macOS (Bash / Zsh)</b></summary>
<br>

```bash
python3 -m venv .venv
source .venv/bin/activate
```
</details>

<details>
<summary><b>Windows (PowerShell)</b></summary>
<br>

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```
</details>

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install cirq
```

---

## Experiment Breakdown

### Execution & Sample Output

Run the baseline experiment from the repository root:

```bash
python test_cirq.py
```

**Expected Console Output:**

```text
0: ───X^0.5───M('m')───
m=10110
```

*(Note: Because `repetitions=5` samples probabilistically from an equal superposition, the exact bitstring sequence `m=...` will vary across executions.)*

---

### Source Implementation (`test_cirq.py`)

```python
import cirq

# 1. Allocate a single qubit on a 1D linear grid
q = cirq.LineQubit(0)

# 2. Construct the circuit with a sqrt(X) gate and measurement
circuit = cirq.Circuit(
    cirq.X(q)**0.5,
    cirq.measure(q, key='m')
)

print(circuit)

# 3. Initialize the local simulator and sample 5 shots
sim = cirq.Simulator()
print(sim.run(circuit, repetitions=5))
```

---

### Gate-by-Gate Pipeline & Mathematical Formulation

| Stage | Cirq Operation | Physical & Mathematical Effect |
| :--- | :--- | :--- |
| **1. Qubit Initialization** | `cirq.LineQubit(0)` | Allocates qubit $0$ on a 1D lattice, initialized in the ground state $\vert 0 \rangle$. |
| **2. Superposition Gate** | `cirq.X(q)**0.5` | Applies the square-root-of-NOT ($\sqrt{X}$) rotation on the Bloch sphere. |
| **3. Basis Measurement** | `cirq.measure(q, key='m')` | Projects the state onto the computational $Z$-basis and logs results to `'m'`. |
| **4. Shot Sampling** | `sim.run(..., repetitions=5)` | Executes 5 independent statevector evaluations and samples bit outcomes. |

#### Unitary Matrix Evolution

Starting from the computational basis state $\vert 0 \rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$, applying the $\sqrt{X}$ unitary operator transforms the state vector as follows:

$$\sqrt{X}\vert 0 \rangle = \frac{1}{2}\begin{pmatrix} 1+i & 1-i \\ 1-i & 1+i \end{pmatrix} \begin{pmatrix} 1 \\ 0 \end{pmatrix} = \frac{1+i}{2}\vert 0 \rangle + \frac{1-i}{2}\vert 1 \rangle$$

#### Theoretical Born-Rule Probabilities

$$P(0) = \left\vert \frac{1+i}{2} \right\vert^2 = \frac{1}{2} \quad (50\%), \qquad P(1) = \left\vert \frac{1-i}{2} \right\vert^2 = \frac{1}{2} \quad (50\%)$$

With a small sample size (`repetitions=5`), empirical frequencies exhibit natural binomial variance around the ideal $50:50$ split.

---

## Learning Roadmap

Structured milestones planned to expand this sandbox into multi-qubit and algorithmic workflows:

- [ ] **Multi-Qubit Entanglement:** Construct Bell states ($\vert \Phi^+ \rangle$) and GHZ states using $H$ and $CNOT$ gates.
- [ ] **Gate Set Exploration:** Benchmark Pauli ($X, Y, Z$), Hadamard ($H$), phase ($S, T$), and continuous rotation gates ($R_x, R_y, R_z$).
- [ ] **Statevector & Density Matrix Analysis:** Inspect exact complex amplitudes prior to measurement via `sim.simulate()`.
- [ ] **Quantum Communication Protocols:** Implement quantum teleportation and superdense coding circuits.
- [ ] **Noise Modeling:** Compare ideal simulator outputs against depolarizing and amplitude-damping noise channels.
- [ ] **Variational Algorithms:** Prototype parameterized quantum circuits (PQC) and basic VQE workflows.

---

## Repository Maintenance & Reproducibility

- **Environment Isolation:** Keep virtual environments (`venv/`, `.venv/`) strictly local and out of version control; always recreate environments using the setup steps above.
- **Directory Hygiene:** Keep custom experiment scripts and project documentation at the root level separate from the bundled `Cirq-main/` upstream source tree.
- **Version Logging:** Record the exact Cirq package version when benchmarking or logging simulation results:

```bash
python -c "import cirq; print(cirq.__version__)"
```

---

## References

- [Cirq Official Documentation](https://quantumai.google/cirq)
- [Cirq Installation Guide](https://quantumai.google/cirq/start/install)
- [Cirq GitHub Repository](https://github.com/quantumlib/Cirq)
