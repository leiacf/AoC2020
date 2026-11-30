#Advent of Code 2026 Day 02

from tools import files
import time

def test():

    data = [
    
    "1-3 a: abcde",
    "1-3 b: cdefg",
    "2-9 c: ccccccccc"

    ]

    return data

def parse(data):

    passwords = []

    for line in data:

        numbers, letter, password = line.split(" ")

        low, high = [ int(n) for n in numbers.split("-")]
        letter = letter[0]
   
        passwords.append([low, high, letter, password])

    return passwords

def calculate_valid(passwords):

    valid = 0

    for low, high, letter, password in passwords:

        if password.count(letter) >= low and password.count(letter) <= high:
            valid += 1

    return valid

def calculate_better(passwords):

    valid = 0

    for first, second, letter, password in passwords:

        count = 0

        if password[first-1] == letter:
            count += 1
        if password[second-1] == letter:
            count += 1
        if count == 1:
            valid += 1

    return valid
    
def part1(data):

    passwords = parse(data)
    valid = calculate_valid(passwords)

    print("Part 1: {}".format(valid))


def part2(data):

    passwords = parse(data)
    valid = calculate_better(passwords)

    print("Part 2: {} ".format(valid))

filename = "../input/02.txt"
data = files.input_as_list(filename)
#data = test()

print()

start1 = time.perf_counter()
part1(data)
end1 = time.perf_counter()

start2 = time.perf_counter()
part2(data)
end2 = time.perf_counter()

print()
print("Spent {:>7.3f} seconds on Part 1".format(end1-start1))
print("Spent {:>7.3f} seconds on Part 2".format(end2-start2))