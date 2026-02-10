# Markov Chain Generator

A flexible **variable-order Markov chain** implementation for sequence generation in Python. This project demonstrates how to build, train, and use Markov chains of different orders to generate new sequences based on learned patterns.

## Overview

This notebook implements a Markov chain model that:
- Learns transition probabilities from training sequences
- Supports variable order (1st-order, 2nd-order, 3rd-order, etc.)
- Generates new sequences following learned statistical patterns
- Enforces custom rules during both training and generation

## Features

- **Variable Order Markov Chains**: Configure the depth of pattern recognition (order 1-N)
- **Rule-Based Generation**: Implements custom constraints on generated sequences
- **Training Data Generation**: Creates synthetic digit sequences with built-in biases
- **Probabilistic Sampling**: Uses weighted random sampling for realistic generation

## Training Data Rules

The training sequences follow two specific rules:

1. **Rule 1**: Never 2 equal digits in a row (no consecutive duplicates)
2. **Rule 2**: The digit 6 is always followed by 7

These rules are learned by the Markov chain and influence the generated sequences.

## Markov Chain Order Explained

The **order** of a Markov chain determines how much history it considers:

- **Order 1** (First-order): Predicts based on the current digit only
  - Example: `P(next | current)`
  - Captures simple transitions like "5 → 3" patterns

- **Order 2** (Second-order): Predicts based on the last 2 digits
  - Example: `P(next | prev2, prev1)`
  - Captures patterns like "5,7 → 3"

- **Order 3+** (Higher-order): Predicts based on the last N digits
  - Example: `P(next | prev3, prev2, prev1)`
  - Captures longer sequences and more complex patterns

**Trade-off**: Higher orders capture more complex patterns but require exponentially more training data.

## Installation

### Requirements

- Python 3.7 or higher
- Standard library only (no external dependencies)

### Setup

```bash
# Clone the repository
git clone https://github.com/simonsimonski/markov-chain-testing.git
cd markov-chain-testing

# Open the notebook
jupyter notebook markov_test.ipynb
```

Alternatively, open in VS Code with the Jupyter extension.

## Usage

### Basic Usage

1. **Run Cell 1**: Import libraries and generate training data
2. **Run Cell 2**: Build the Markov chain with specified order
3. **Run Cell 3**: Generate new sequences

### Customization

**Change Markov Chain Order:**
```python
ORDER = 2  # Change to 1, 2, 3, etc.
markov_chain = build_markov_chain(digits, order=ORDER)
```

**Generate Custom Length Sequences:**
```python
seq = generate_sequence(markov_chain, order=ORDER, length=20)
```

**Specify Starting State:**
```python
# For order 1
seq = generate_sequence(markov_chain, order=1, start_state=5)

# For order 2
seq = generate_sequence(markov_chain, order=2, start_state=(5, 7))
```

### Example Output

```python
# With ORDER = 2
Markov chain of order 2:
After (0, 1): {8: 0.5, 3: 0.5}
After (0, 3): {9: 0.333, 2: 0.333, 5: 0.333}
...

Generated sequences (order 2):
Sequence 1: [3, 9, 2, 5, 8, 1, 4, 9, 3, 2]
Sequence 2: [6, 7, 3, 5, 1, 8, 9, 4, 2, 0]
...
```

## How It Works

### 1. Training Phase

The `build_markov_chain()` function:
1. Scans through training sequences
2. Counts transitions from each state to next digits
3. Converts counts to probabilities
4. Returns a dictionary mapping states to probability distributions

### 2. Generation Phase

The `generate_sequence()` function:
1. Starts from an initial state (random or specified)
2. Samples the next digit using weighted probabilities
3. Updates the state using a sliding window
4. Repeats until desired length is reached

### 3. State Representation

- **Order 1**: State is a single digit (e.g., `5`)
- **Order 2+**: State is a tuple of digits (e.g., `(5, 7)`)

## Code Structure

```
markov_test.ipynb
├── Section 1: Training Data & Model Building
│   ├── Generate synthetic sequences with rules
│   └── Build Markov chain of specified order
│
├── Section 2: Sequence Generation
│   └── Generate new sequences using trained model
│
└── Section 3: Experimentation & Analysis
    └── Test different orders and parameters
```

## Examples & Experiments

### Experiment 1: Compare Different Orders

```python
for order in [1, 2, 3]:
    chain = build_markov_chain(digits, order=order)
    seq = generate_sequence(chain, order=order, length=15)
    print(f"Order {order}: {seq}")
```

### Experiment 2: Analyze State Space

```python
print(f"Number of unique states: {len(markov_chain)}")
print(f"Average transitions per state: {sum(len(v) for v in markov_chain.values()) / len(markov_chain)}")
```

## Limitations

- **Data Requirements**: Higher-order chains need exponentially more training data
- **Sparsity**: With limited data, high-order chains may have many unique states with few examples
- **Memory**: State space grows as `vocabulary_size^order`

## Contributing

Feel free to open issues or submit pull requests with improvements!

## License

MIT License - See [LICENSE](LICENSE) file for details

## Author

Created as an educational example of Markov chain implementation for sequence generation.

## References

- [Markov Chain - Wikipedia](https://en.wikipedia.org/wiki/Markov_chain)
- [N-gram Language Models](https://web.stanford.edu/~jurafsky/slp3/)
