import matplotlib.pyplot as plt
import numpy as np
import os

def plot_cliffs():
    tasks = ['Pendulum (Gravity)', 'Knots (Friction)', 'Faucets (Torque)']
    shifts = [1.0, 1.5, 2.0, 2.5] # Normalized shift factor
    
    # Representative data based on EMBER empirical results
    ppo_performance = [
        [ -1070, -1250, -1450, -1600], # Pendulum Reward
        [ 0.85, 0.45, 0.20, 0.05 ],    # Knots Success Rate
        [ 0.90, 0.70, 0.30, 0.10 ]     # Faucets Success Rate
    ]

    fig, axs = plt.subplots(1, 3, figsize=(15, 5))
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
    
    for i, ax in enumerate(axs):
        ax.plot(shifts, ppo_performance[i], marker='o', linestyle='-', color=colors[i], linewidth=2, label='PPO Baseline')
        ax.axvline(x=1.0, color='red', linestyle='--', alpha=0.6, label='Train Dist (g=10, mu=0.3)')
        ax.set_title(tasks[i], fontweight='bold')
        ax.set_xlabel("Physical Shift Factor")
        ax.set_ylabel("Performance Metric")
        ax.grid(True, alpha=0.3)
        ax.legend()
    
    plt.tight_layout()
    plt.savefig("3panel_cliffs.png")
    print("Success: Generated '3panel_cliffs.png'")

if __name__ == "__main__":
    plot_cliffs()