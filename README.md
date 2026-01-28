# Game AI with Minimax Algorithm

A strategic game AI implementation using the Minimax algorithm with Alpha-Beta Pruning for optimal decision-making in adversarial game scenarios.

## Overview

This project implements two game-playing agents using different search strategies:
- **Part 1**: Basic Minimax algorithm
- **Part 2**: Minimax with Alpha-Beta Pruning optimization

Both agents play a strategic tile-based game where the goal is to position specific tiles in target locations while preventing the opponent from winning.

## Features

- ✅ **Minimax Algorithm**: Complete implementation of the minimax search algorithm
- ✅ **Alpha-Beta Pruning**: Optimized version that reduces the search space significantly
- ✅ **State Space Management**: Efficient game state representation and manipulation
- ✅ **Terminal State Detection**: Win/loss condition checking
- ✅ **Move Generation**: Valid move generation with blocking mechanics
- ✅ **Performance Metrics**: Expanded node counting and depth tracking

## Algorithm Details

### Minimax Algorithm
The minimax algorithm explores the game tree to find the optimal move by:
- Maximizing the score for the current player
- Minimizing the score for the opponent
- Recursively evaluating all possible game states up to a maximum depth

### Alpha-Beta Pruning
An optimization technique that:
- Prunes branches that cannot affect the final decision
- Reduces the number of nodes evaluated
- Maintains the same optimal result as minimax but with better performance

## Files

- **`part1.py`**: Basic Minimax implementation
- **`part2.py`**: Minimax with Alpha-Beta Pruning
- **`test_cases/input/`**: Test input files for validation

## Usage

### Running Part 1 (Basic Minimax)
```bash
python part1.py <input_file> <output_file>
```

### Running Part 2 (Alpha-Beta Pruning)
```bash
python part2.py <input_file> <output_file>
```

### Input Format
The input file contains the initial game state matrix and agent information.

### Output Format
The output file contains:
- `min_max_value`: The minimax value of the root node
- `number_of_expanded_nodes`: Total nodes expanded during search
- `maximum_number_of_moves`: Maximum depth reached

## Game Rules

- Two agents compete on a 3x3 grid
- Agent 1 wins by placing tiles 1 and 2 in the top-left corner
- Agent 2 wins by placing tiles 8 and 9 in the bottom-right corner
- Agents can block opponent tiles after they remain in the same position for multiple turns
- Maximum search depth is limited to prevent infinite recursion

## Performance

The Alpha-Beta Pruning version (Part 2) typically expands significantly fewer nodes compared to the basic Minimax (Part 1) while producing identical results, demonstrating the efficiency of the pruning technique.

## Technologies

- Python 3
- Object-Oriented Programming
- Tree Search Algorithms
- Game Theory

## Author

Ceyda İrem Irwin
