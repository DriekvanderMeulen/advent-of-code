# Advent of Code

This repository contains my solutions for Advent of Code 2025 challenges. I use this project to practice problem solving.

I treat each puzzle as a small design and reasoning exercise. The goal is not only to get the correct output but to understand why the solution works and to document that thinking clearly.

---

## Repository structure

Each day or puzzle group lives in a folder named with a number:

* `/n`  
  Represents a specific day or puzzle set, where `n` is the day number

* `/1`
* `/2`
* `/3`

Within each challenge folder you will find:

* `input.txt`  
  The puzzle input for that day or challenge

* `main.py`  
  The actual solution code  
  Typically reads from `input.txt` and prints the answers for that part

* `query.md`  
  The problem provided by advent of code to solve, with my correct solution bellow.

---

## Workflow

My process for each challenge looks like this:

1. Read the puzzle on the Advent of Code site
2. Rewrite the problem in my own words
3. Sketch possible approaches, constraints, and edge cases
4. Start implementing a solution in `main.py`

This keeps me honest about my thinking and makes it much easier to review or revisit a solution later.

---

## Use of AI

I do use AI support, but in a very constrained way.

My pattern is:

1. I always write out the problem myself first
2. I think through the solution with pen and paper
3. I start coding in `main.py` based on that plan
4. Only when I get stuck on syntax details or on translating my ideas into clean Python do I ask an unagentic AI for help

In practice this means:

* AI is allowed to help with syntax reminders  
  for example list comprehension quirks or forgotten standard library details
* AI is allowed to help refactor code for readability when the logic is already mine
* AI is not allowed to decide the algorithm for me
* AI is not allowed to inspect the Advent of Code statement and solve the puzzle directly

Therefore the core problem solving, algorithm design, and edge case handling are my responsibility.  
AI is a low level assistant for translation from thought to code, not the driving force behind the solution.

---

## Running a solution

From a challenge folder such as `/1` you can usually run:

```bash
python3 main.py
```
