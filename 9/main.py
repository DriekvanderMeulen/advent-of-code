def main():
	with open('input.txt', 'r') as f:
		lines = f.read().strip().split('\n')
	
	# Find the blank line separator
	blank_line_idx = lines.index('')
	
	# Parse ranges
	ranges = []
	for i in range(blank_line_idx):
		start, end = map(int, lines[i].split('-'))
		ranges.append((start, end))
	
	# Parse ingredient IDs
	ingredient_ids = []
	for i in range(blank_line_idx + 1, len(lines)):
		ingredient_ids.append(int(lines[i]))
	
	# Check which ingredient IDs are fresh
	fresh_count = 0
	for ingredient_id in ingredient_ids:
		is_fresh = False
		for start, end in ranges:
			if start <= ingredient_id <= end:
				is_fresh = True
				break
		if is_fresh:
			fresh_count += 1
	
	print(fresh_count)

if __name__ == '__main__':
	main()
