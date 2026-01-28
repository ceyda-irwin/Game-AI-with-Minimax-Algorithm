import sys


class Node:
    expanded_nodes = 0

    def __init__(self, state_matrix, moving_agent, depth=0, parent=None, move=None, block=None, last_moves=None):
        self.state_matrix = [row[:] for row in state_matrix]
        self.moving_agent = moving_agent
        self.depth = depth
        self.parent = parent
        self.move = move
        self.children = []
        self.block = block.copy() if block else {1: 0, 2: 0, 8: 0, 9: 0}
        self.last_moves = last_moves.copy() if last_moves else {}


    def mark_expanded(self):
        Node.expanded_nodes += 1

    def is_terminal(self, selected_agent, max_depth=10):
        # Check wins
        top_left_cells = (self.state_matrix[0][0], self.state_matrix[0][1])
        bottom_right_cells = (self.state_matrix[2][1], self.state_matrix[2][2])

        # check if agent 1 wins
        if set(top_left_cells) == {1, 2}:
            if selected_agent == 1:
                return 1, self.depth
            else:
                return -1, self.depth

        # check if agent 2 wins
        if set(bottom_right_cells) == {8, 9}:
            if selected_agent == 2:
                return 1, self.depth
            else:
                return -1, self.depth

        # check blocking
        for tile, counter in self.block.items():
            if counter > 2:
                if tile == 1 or tile == 2:
                    owner = 1
                else:
                    owner = 2
                
                if owner == 1:
                    winner = 2
                else:
                    winner = 1
                
                if winner == selected_agent:
                    return 1, self.depth
                else:
                    return -1, self.depth

        # max depth reached
        if self.depth > max_depth:
            return 0, self.depth

        return None

def main():
    
    selected_agent_number = int(sys.argv[1])
    input_file = sys.argv[2]
    output_file = sys.argv[3]

    state_matrix = read_input_file(input_file) # read the input file and get the state matrix

    root_node = Node(state_matrix=state_matrix, moving_agent=selected_agent_number, depth=0) # create the root node
    
    minimax_value, guaranteed_depth = minimax(root_node, depth=10, is_maximizing=True,
                                              selected_agent=selected_agent_number, max_depth=10, alpha=-100, beta=100)
    
    if minimax_value == 0 : 
        max_guaranteed_moves = 0
    else:
        max_guaranteed_moves = guaranteed_depth
    
    # Write output
    write_output_file(output_file, minimax_value, Node.expanded_nodes, max_guaranteed_moves)


#Read the input file and get the state matrix
def read_input_file(input_file):
    state_matrix = []
    for line in open(input_file, "r"):
        if line.strip():  # skip empty lines
            row = [int(number) for number in line.split()]
            state_matrix.append(row)
    return state_matrix

# Minimax algorithm with alpha-beta pruning
def minimax(node, depth, is_maximizing, selected_agent, max_depth=10, alpha=-100, beta=100):

    node.mark_expanded()
    
    # Check terminal
    terminal_result = node.is_terminal(selected_agent, max_depth)
    if terminal_result is not None:
        return terminal_result
    
    if depth <= 0:
        return 0, node.depth
    
    # Generate children
    node.children = generate_children(node, max_depth)
    
    if not node.children:
        return 0, node.depth
    
    if is_maximizing:
        return maximize_minimax_value(node, depth, selected_agent, max_depth, alpha, beta)
    else:
        return minimize_minimax_value(node, depth, selected_agent, max_depth, alpha, beta)

# Find the max value of child nodes with alpha-beta pruning
def maximize_minimax_value(node, depth, selected_agent, max_depth, alpha, beta):
    best_value = -100
    best_depth = -1
    
    for child in node.children:
        child_value, child_depth = minimax(child, depth - 1, False, selected_agent, max_depth, alpha, beta)
        if child_value > best_value:
            best_value = child_value
            best_depth = child_depth
        elif child_value == best_value and child_depth > best_depth:
            best_depth = child_depth
        
        # pruning
        if best_value > alpha:
            alpha = best_value
        if alpha > beta:
            break  

    return best_value, best_depth

# Find the min value of child nodes with alpha-beta pruning
def minimize_minimax_value(node, depth, selected_agent, max_depth, alpha, beta):
    best_value = 100
    best_depth = -1
    
    for child in node.children:
        child_value, child_depth = minimax(child, depth - 1, True, selected_agent, max_depth, alpha, beta)
        if child_value < best_value:
            best_value = child_value
            best_depth = child_depth
        elif child_value == best_value and child_depth > best_depth:
            best_depth = child_depth
        
        # pruning
        if best_value < beta:
            beta = best_value
        if alpha > beta:
            break  
    
    return best_value, best_depth

# Generate all child nodes for the current node
def generate_children(node, max_depth):
    if node.depth > max_depth:
        return []
    
    current_agent = node.moving_agent
    if current_agent == 1:
        agent_tiles = [1, 2]
    else:
        agent_tiles = [8, 9]
    children = []
    
    for tile in agent_tiles:
        last_move_direction = node.last_moves.get(tile)
        valid_moves = get_valid_moves_in_order(node.state_matrix, tile, last_move_direction)
        
        for source_row, source_column, destination_row, destination_column, direction in valid_moves:
            # Apply move to create new state_matrix
            new_state_matrix = apply_move(node.state_matrix, source_row, source_column, destination_row, destination_column)
            
            # Get tile positions on new state_matrix
            tile_positions = get_tile_positions_on_state_matrix(new_state_matrix)
            
            # Update blocking counters
            new_block_counters = update_block_counters(node, tile, tile_positions, current_agent)
            
            # Create and add child node
            child = create_child_node(node, current_agent, tile, direction, new_state_matrix, new_block_counters)
            children.append(child)
    
    return children


# Get the valid moves for a tile in order
def get_valid_moves_in_order(state_matrix, moving_number, last_move_direction):
    valid_moves = []
    opposite_moves = {"U": "D", "L": "R"}
    
    def add(source_row, source_column, destination_row, destination_column, direction):
        # Check if reverse
        if last_move_direction:
            if (opposite_moves.get(last_move_direction) == direction) or (opposite_moves.get(direction) == last_move_direction):
                return  
        valid_moves.append((source_row, source_column, destination_row, destination_column, direction))
    
    if moving_number == state_matrix[0][0]:
        if state_matrix[0][1] == 0: add(0,0,0,1,'R')
        if state_matrix[1][0] == 0: add(0,0,1,0,'D')
    elif moving_number == state_matrix[0][1]:
        if state_matrix[0][2] == 0: add(0,1,0,2,'R')
        if state_matrix[1][1] == 0: add(0,1,1,1,'D')
        if state_matrix[0][0] == 0: add(0,1,0,0,'L')
    elif moving_number == state_matrix[0][2]:
        if state_matrix[1][2] == 0: add(0,2,1,2,'D')
        if state_matrix[0][1] == 0: add(0,2,0,1,'L')
    elif moving_number == state_matrix[1][0]:
        if state_matrix[0][0] == 0: add(1,0,0,0,'U')
        if state_matrix[1][1] == 0: add(1,0,1,1,'R')
        if state_matrix[2][0] == 0: add(1,0,2,0,'D')
    elif moving_number == state_matrix[1][1]:
        if state_matrix[0][1] == 0: add(1,1,0,1,'U')
        if state_matrix[1][2] == 0: add(1,1,1,2,'R')
        if state_matrix[2][1] == 0: add(1,1,2,1,'D')
        if state_matrix[1][0] == 0: add(1,1,1,0,'L')
    elif moving_number == state_matrix[1][2]:
        if state_matrix[0][2] == 0: add(1,2,0,2,'U')
        if state_matrix[2][2] == 0: add(1,2,2,2,'D')
        if state_matrix[1][1] == 0: add(1,2,1,1,'L')
    elif moving_number == state_matrix[2][0]:
        if state_matrix[1][0] == 0: add(2,0,1,0,'U')
        if state_matrix[2][1] == 0: add(2,0,2,1,'R')
    elif moving_number == state_matrix[2][1]:
        if state_matrix[1][1] == 0: add(2,1,1,1,'U')
        if state_matrix[2][2] == 0: add(2,1,2,2,'R')
        if state_matrix[2][0] == 0: add(2,1,2,0,'L')
    elif moving_number == state_matrix[2][2]:
        if state_matrix[1][2] == 0: add(2,2,1,2,'U')
        if state_matrix[2][1] == 0: add(2,2,2,1,'L')
    
    return valid_moves

# Apply a move to the state_matrix
def apply_move(state_matrix, source_row, source_column, destination_row, destination_column):
    new_state_matrix = [row[:] for row in state_matrix]
    # Move tile from source to destination, source becomes empty (0)
    new_state_matrix[destination_row][destination_column] = new_state_matrix[source_row][source_column]
    new_state_matrix[source_row][source_column] = 0
    return new_state_matrix

# Get the positions of all tiles on the state_matrix
def get_tile_positions_on_state_matrix(state_matrix):
    tile_positions = {}
    for row in range(3):
        for column in range(3):
            value = state_matrix[row][column]
            if value in (1, 2, 8, 9):
                tile_positions[value] = (row, column)
    return tile_positions


# Update blocking counters after a move
def update_block_counters(node, tile, tile_positions, current_agent):
    agent1s_zone = {(0, 0), (0, 1)}
    agent2s_zone = {(2, 1), (2, 2)}
    new_block_counter = node.block.copy()
    
    # Reset counter for the tile that just moved
    new_block_counter[tile] = 0
    
    if current_agent == 1:
        for opponent_tile in (8, 9):
            if (opponent_tile in tile_positions) and (tile_positions[opponent_tile] in agent1s_zone):
                new_block_counter[opponent_tile] = new_block_counter[opponent_tile] + 1
            else:
                new_block_counter[opponent_tile] = 0
        
        # For agent 1's other tile
        for agent_tile in (1, 2):
            if agent_tile != tile:
                if (agent_tile in tile_positions) and (tile_positions[agent_tile] not in agent2s_zone):
                    new_block_counter[agent_tile] = 0
    else:
        for opponent_tile in (1, 2):
            if (opponent_tile in tile_positions) and (tile_positions[opponent_tile] in agent2s_zone):
                new_block_counter[opponent_tile] = new_block_counter[opponent_tile] + 1
            else:
                new_block_counter[opponent_tile] = 0
        
        # For agent 2's other tile
        for agent_tile in (8, 9):
            if agent_tile != tile:
                if (agent_tile in tile_positions) and (tile_positions[agent_tile] not in agent1s_zone):
                    new_block_counter[agent_tile] = 0
    
    return new_block_counter

# Create a child node
def create_child_node(node, current_agent, tile, direction, new_state_matrix, new_block_counters):
    new_last_moves = node.last_moves.copy()
    new_last_moves[tile] = direction
    
    child = Node(
        state_matrix=new_state_matrix,
        moving_agent=(2 if current_agent == 1 else 1),
        depth=node.depth + 1,
        parent=node,
        move=(tile, direction),
        block=new_block_counters,
        last_moves=new_last_moves,
    )
    return child


#Write the output file
def write_output_file(output_file, min_max_value, number_of_expanded_nodes, max_number_of_moves):
    output_file_handle = open(output_file, "w")
    output_file_handle.write("min_max_value: " + str(min_max_value) + "\n")
    output_file_handle.write("number_of_expanded_nodes: " + str(number_of_expanded_nodes) + "\n")
    output_file_handle.write("maximum_number_of_moves: " + str(max_number_of_moves) + "\n")
    output_file_handle.close()



if __name__ == "__main__":
    main()
