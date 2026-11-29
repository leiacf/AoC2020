#Advent of Code 2026 Day 01

from tools import files
import time

def test():

    data = [
        1721,
        979,
        366,
        299,
        675,
        1456,
    ]

    return data

def parse(data):
    for i, number in enumerate(data):
        number = int(number)
        data[i] = number

    return data

def find_numbers(data):

    for a in data:
        if (2020-a) in data:
            return a*(2020-a)
    return 0

def find_three_numbers(data):

    searchable = set(data)

    for a in data:
        for b in data:
            if (a+b >=2020):
                continue
            if (2020-a-b) in searchable:
                return a*b*(2020-a-b)
            
def part1(data):

    parsed = parse(data)
    result = find_numbers(parsed)

    print("Part 1: {}".format(result))


def part2(data):

    parsed = parse(data)
    result = find_three_numbers(parsed)

    print("Part 2: {} ".format(result))

filename = "../input/01.txt"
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
print("Spent {:>7.5f} seconds on Part 1".format(end1-start1))
print("Spent {:>7.5f} seconds on Part 2".format(end2-start2))