from __future__ import annotations


def parse_instructions(file_path: str) -> list[str]:
	with open(file_path, 'r', encoding='utf-8') as file:
		lines = [line.strip() for line in file.readlines()]

	return [line for line in lines if line]


def apply_instructions(
	start_value: int,
	instructions: list[str],
) -> tuple[int, int]:
	current_value = start_value
	max_value = 100
	zero_hits = 0

	for instruction in instructions:
		direction = instruction[0]
		amount = int(instruction[1:])

		if direction == 'L':
			current_value = (current_value - amount) % max_value
		elif direction == 'R':
			current_value = (current_value + amount) % max_value
		else:
			raise ValueError(f'Unknown direction in instruction: {instruction}')

		if current_value == 0:
			zero_hits += 1

	return current_value, zero_hits


def main() -> None:
	file_path = 'input.txt'

	start_value = 50
	instructions = parse_instructions(file_path)
	result, zero_hits = apply_instructions(start_value, instructions)

	print(result)
	print(zero_hits)


if __name__ == '__main__':
	main()