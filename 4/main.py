def has_matching_halves(num_str: str) -> bool:
	"""Check if a number string has matching halves when split in the center."""
	if len(num_str) % 2 != 0:
		return False
	
	mid = len(num_str) // 2
	first_half = num_str[:mid]
	second_half = num_str[mid:]
	
	return first_half == second_half


def has_repeating_pattern(num_str: str) -> bool:
	"""Check if a number string has a repeating pattern."""
	if len(num_str) < 2:
		return False
	
	for pattern_len in range(1, len(num_str) // 2 + 1):
		if len(num_str) % pattern_len != 0:
			continue
		
		pattern = num_str[:pattern_len]
		repetitions = len(num_str) // pattern_len
		
		if pattern * repetitions == num_str:
			return True
	
	return False


def is_valid_number(num_str: str) -> bool:
	"""Check if number has matching halves OR repeating pattern."""
	return has_matching_halves(num_str) or has_repeating_pattern(num_str)


def main():
	with open('input.txt', 'r') as f:
		content = f.read().strip()
	
	ranges = []
	for range_str in content.split(','):
		start, end = map(int, range_str.split('-'))
		ranges.append((start, end))
	
	valid_sum = 0
	
	for start, end in ranges:
		for num in range(start, end + 1):
			num_str = str(num)
			if is_valid_number(num_str):
				valid_sum += num
	
	print(valid_sum)


if __name__ == '__main__':
	main()