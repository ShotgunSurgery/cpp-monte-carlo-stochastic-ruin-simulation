# cpp-monte-carlo-stochastic-ruin-simulation

## Description

A C++ Monte Carlo simulation of a stochastic process with asymmetric payoff and an absorbing failure state, designed to study path dependence, ruin probability, and survivorship bias under repeated random exposure.

## Objective

To demonstrate that in systems dominated by randomness, outcomes cannot be evaluated from a single realized path or from expectation alone, and must be analyzed across distributions of many possible paths.

## Model

- Initial capital: 100  
- Repeated Bernoulli trials (biased coin)  
- Gain on success: +5  
- Loss on failure: −6  
- Probability of success: 0.51  
- Termination conditions:
  - Capital ≤ 0 (ruin)
  - 1000 iterations (time horizon)

## Implementation

- Random number generation: `std::mt19937` seeded via `std::random_device`
- Outcome modeling: `std::bernoulli_distribution`
- Independent path simulation via nested loops
- One row of output per path
- Results persisted to CSV for external analysis

## Analysis

Post-simulation analysis performed using Python and matplotlib:

- Ruin fraction
- Survival time distribution
- Final capital distribution
- Conditional survivor analysis (survivorship bias)
- Cumulative ruin probability over time

## Key Result

Despite positive expected value per iteration, the majority of paths terminate in ruin, illustrating the dominance of survival constraints and path dependence over expectation.

## Scope

This project is not a strategy optimizer or gambling model. It is a structural analysis of stochastic systems with asymmetric downside and absorbing states.

## References

- Nassim Nicholas Taleb, *Fooled by Randomness*
- Monte Carlo methods
- Absorbing-state stochastic processes
