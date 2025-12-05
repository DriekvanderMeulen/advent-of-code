def count_accessible_neighbors(grid, i, j):
	rows = len(grid)
	cols = len(grid[0])
	count = 0
	
	directions = [
		(-1, -1), (-1, 0), (-1, 1),
		(0, -1),           (0, 1),
		(1, -1),  (1, 0),  (1, 1)
	]
	
	for di, dj in directions:
		ni, nj = i + di, j + dj
		if 0 <= ni < rows and 0 <= nj < cols:
			if grid[ni][nj] == '@':
				count += 1
	
	return count


def remove_accessible_rolls(grid):
	rows = len(grid)
	cols = len(grid[0])
	total_removed = 0
	
	# Convert to list of lists for mutability
	grid_list = [list(row) for row in grid]
	
	# Keep removing until no more can be removed
	while True:
		to_remove = []
		
		# Find all accessible rolls
		for i in range(rows):
			for j in range(cols):
				if grid_list[i][j] == '@':
					neighbor_count = count_accessible_neighbors(grid_list, i, j)
					if neighbor_count < 4:
						to_remove.append((i, j))
		
		# If no rolls to remove, we're done
		if not to_remove:
			break
		
		# Remove the accessible rolls
		for i, j in to_remove:
			grid_list[i][j] = '.'
			total_removed += 1
	
	return total_removed


def main():
	with open('input.txt', 'r') as f:
		grid = [line.strip() for line in f.readlines()]
	
	result = remove_accessible_rolls(grid)
	print(result)


if __name__ == '__main__':
	main()

