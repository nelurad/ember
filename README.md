# EMBER: Embodied Benchmark for Evaluation and Reasoning

Official implementation of the EMBER framework for evaluating "mind-to-muscle" generalization.

## 🚀 Overview
EMBER isolates the agent's ability to adapt motoric behavior across variations in physical interaction. It decouples **kinematic trajectory** (the mind) from **dynamic stability** (the muscle).

## 🧪 Task Families
1. **EMBER-Pendulum:** Classical dynamics under gravitational shift.
2. **EMBER-Knots:** Deformable manipulation under friction variance.
3. **EMBER-Faucets:** Mechanical interaction under torque resistance.
4. **EMBER-Pilates:** Force-vector inversion tasks (e.g., The "Saw").

## 🛠️ Installation
```bash
pip install -e .
```

## 📊 Reproducing Results
To generate the "Generalization Cliff" plots (Figure 3 in the paper):
```bash
python scripts/generate_plots.py
```
