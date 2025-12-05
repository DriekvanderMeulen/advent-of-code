def main():
	with open('input.txt', 'r') as f:
		lines = f.read().strip().split('\n')
	
	total_sum = 0
	
	for line in lines:
		if not line:
			continue
		
		max_two_digit = 0
		for i in range(len(line)):
			for j in range(i + 1, len(line)):
				two_digit = int(line[i] + line[j])
				max_two_digit = max(max_two_digit, two_digit)
		
		total_sum += max_two_digit
	
	print(total_sum)


if __name__ == '__main__':
	main()