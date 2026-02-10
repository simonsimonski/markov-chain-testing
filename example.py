"""
Markov Chain Generator - Standalone Python Script

This script demonstrates the core functionality of the Markov chain
generator without requiring Jupyter notebook.

Usage:
    python example.py
"""

import random
from collections import defaultdict


def generate_training_data(num_sequences=20):
    """
    Generate biased digit sequences following specific rules.
    
    Rule 1: Never 2 equal digits in a row
    Rule 2: 6 is always followed by 7
    
    Returns:
        List of sequences (each sequence is a list of digits)
    """
    digits = []
    for i in range(num_sequences):
        innerdigit = []
        bias = random.random()
        for _ in range(random.randint(3, 15)):
            # Generate a new digit
            if random.random() < bias:
                new_digit = random.randint(0, 4)  # Biased towards lower digits
            else:
                new_digit = random.randint(5, 9)  # Biased towards higher digits
            
            # Rule 1: Never 2 equal digits in a row
            while innerdigit and new_digit == innerdigit[-1]:
                if random.random() < bias:
                    new_digit = random.randint(0, 4)
                else:
                    new_digit = random.randint(5, 9)
            
            innerdigit.append(new_digit)
            
            # Rule 2: 6 is always followed by 7
            if new_digit == 6:
                innerdigit.append(7)
        
        digits.append(innerdigit)
    
    return digits


def build_markov_chain(sequences, order=1):
    """
    Build a Markov chain of specified order.
    
    Args:
        sequences: List of sequences to learn from
        order: Order of the Markov chain (1 = first-order, 2 = second-order, etc.)
    
    Returns:
        Dictionary mapping states to next-digit probabilities
    """
    transitions = defaultdict(lambda: defaultdict(int))
    
    for sequence in sequences:
        # Need at least (order + 1) elements to create a transition
        for i in range(len(sequence) - order):
            # State is a tuple of 'order' consecutive digits
            if order == 1:
                state = sequence[i]
            else:
                state = tuple(sequence[i:i + order])
            
            next_digit = sequence[i + order]
            transitions[state][next_digit] += 1
    
    # Convert counts to probabilities
    markov_chain = {}
    for state, next_digits in transitions.items():
        total = sum(next_digits.values())
        markov_chain[state] = {
            next_digit: count / total 
            for next_digit, count in next_digits.items()
        }
    
    return markov_chain


def generate_sequence(markov_chain, order, length=10, start_state=None):
    """
    Generate a new sequence using the Markov chain.
    
    Args:
        markov_chain: Dictionary of transition probabilities
        order: Order of the Markov chain (must match the chain used)
        length: Length of sequence to generate
        start_state: Starting state (if None, choose randomly from available states)
    
    Returns:
        List of generated digits
    """
    if not markov_chain:
        return []
    
    if start_state is None:
        # Start with a random state that has transitions
        start_state = random.choice(list(markov_chain.keys()))
    
    # Initialize sequence based on order
    if order == 1:
        sequence = [start_state]
        current_state = start_state
    else:
        sequence = list(start_state)
        current_state = start_state
    
    for _ in range(length - len(sequence)):
        # If current state has no transitions (end state), stop
        if current_state not in markov_chain:
            break
        
        # Get next digits and their probabilities
        next_digits = list(markov_chain[current_state].keys())
        probabilities = list(markov_chain[current_state].values())
        
        # Sample next digit based on probabilities
        next_digit = random.choices(next_digits, weights=probabilities)[0]
        sequence.append(next_digit)
        
        # Update current state
        if order == 1:
            current_state = next_digit
        else:
            # Slide the window: drop first digit, add new digit
            current_state = tuple(list(current_state)[1:] + [next_digit])
    
    return sequence


def main():
    """Main function demonstrating the Markov chain generator."""
    print("=" * 60)
    print("Markov Chain Generator - Example")
    print("=" * 60)
    
    # Generate training data
    print("\n1. Generating training data...")
    sequences = generate_training_data(num_sequences=50)
    print(f"   Created {len(sequences)} training sequences")
    print(f"   Example sequence: {sequences[0]}")
    
    # Test different orders
    for order in [1, 2, 3]:
        print(f"\n2. Building Markov chain of order {order}...")
        markov_chain = build_markov_chain(sequences, order=order)
        print(f"   Total states: {len(markov_chain)}")
        
        # Show a few states
        if order == 1:
            print("   Sample transitions:")
            for state in sorted(list(markov_chain.keys())[:5]):
                print(f"      After {state}: {dict(markov_chain[state])}")
        else:
            print("   Sample transitions:")
            for state in sorted(list(markov_chain.keys())[:3]):
                print(f"      After {state}: {dict(markov_chain[state])}")
        
        # Generate sequences
        print(f"\n3. Generating sequences (order {order}):")
        for i in range(3):
            seq = generate_sequence(markov_chain, order=order, length=15)
            print(f"   Sequence {i+1}: {seq}")
    
    print("\n" + "=" * 60)
    print("Done!")
    print("=" * 60)


if __name__ == "__main__":
    main()
