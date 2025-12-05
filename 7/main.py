def count_accessible_rolls(grid):
	rows = len(grid)
	cols = len(grid[0])
	accessible_count = 0
	
	directions = [
		(-1, -1), (-1, 0), (-1, 1),
		(0, -1),           (0, 1),
		(1, -1),  (1, 0),  (1, 1)
	]
	
	for i in range(rows):
		for j in range(cols):
			if grid[i][j] == '@':
				neighbor_count = 0
				
				for di, dj in directions:
					ni, nj = i + di, j + dj
					if 0 <= ni < rows and 0 <= nj < cols:
						if grid[ni][nj] == '@':
							neighbor_count += 1
				
				if neighbor_count < 4:
					accessible_count += 1
	
	return accessible_count


def main():
	with open('input.txt', 'r') as f:
		grid = [line.strip() for line in f.readlines()]
	
	result = count_accessible_rolls(grid)
	print(result)


if __name__ == '__main__':
	main()

