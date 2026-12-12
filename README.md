# Stochastic SIR Epidemic Model

## English

### Project overview
This project implements a stochastic SIR (Susceptible–Infected–Recovered) model to simulate the spread of an infectious disease in a closed population. It tracks the number of susceptible, infected, and recovered individuals over time and visualizes the results across multiple simulation runs.

### Model and simulation setup
- Population size: `N = 1,000`
- Initial infected individuals: `I₀ = 1`
- Initial recovered individuals: `R₀ = 0`
- Initial susceptible individuals: `S₀ = N − I₀ − R₀`
- Transmission parameter: `β = 0.05`
- Recovery parameter: `γ = 0.10`
- Time step: 1 day
- Simulation horizon: 160 days
- Number of independent simulations: 50

At each time step, new infections and recoveries are sampled from binomial distributions. The script plots the susceptible, infected, and recovered population paths for each simulation.

For the selected parameters, the basic reproduction number is `β / γ = 0.5`, indicating that the simulated outbreak tends to die out rather than grow into a large epidemic.

### Technologies
- Python
- NumPy
- Matplotlib

### Run the simulation
Install the required packages:

```bash
pip install numpy matplotlib
