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
	
	# Sort ranges by start value
	ranges.sort(key=lambda x: x[0])
	
	# Merge overlapping ranges
	merged_ranges = []
	current_start, current_end = ranges[0]
	
	for start, end in ranges[1:]:
		if start <= current_end + 1:  # Overlapping or adjacent
			current_end = max(current_end, end)
		else:
			merged_ranges.append((current_start, current_end))
			current_start, current_end = start, end
	
	merged_ranges.append((current_start, current_end))
	
	# Calculate total count of unique IDs
	total_fresh = 0
	for start, end in merged_ranges:
		total_fresh += (end - start + 1)
	
	print(total_fresh)

if __name__ == '__main__':
	main()
