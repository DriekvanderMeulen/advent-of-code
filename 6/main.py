def find_max_twelve_digit(line: str) -> int:
	"""Find the maximum 12-digit number formed by selecting any 12 digits
	from left to right (not necessarily consecutive) using greedy approach."""
	if len(line) < 12:
		return 0
	
	selected_digits = []
	current_pos = 0
	
	for digit_idx in range(12):
		remaining_digits = 12 - digit_idx - 1
		search_end = len(line) - remaining_digits
		
		max_digit = '0'
		max_pos = current_pos
		for i in range(current_pos, search_end):
			if line[i] > max_digit:
				max_digit = line[i]
				max_pos = i
		
		selected_digits.append(max_digit)
		current_pos = max_pos + 1
	
	return int(''.join(selected_digits))


def main():
	with open('../5/input.txt', 'r') as f:
		lines = f.read().strip().split('\n')
	
	total_sum = 0
	
	for line in lines:
		if not line:
			continue
		
		max_twelve_digit = find_max_twelve_digit(line)
		total_sum += max_twelve_digit
	
	print(total_sum)


if __name__ == '__main__':
	main()