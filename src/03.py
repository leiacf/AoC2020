#Advent of Code 2020 Day 03

from tools import files
import time

def test():

    data = [

        "..##.......",
        "#...#...#..",
        ".#....#..#.",
        "..#.#...#.#",
        ".#...##..#.",
        "..#.##.....",
        ".#.#.#....#",
        ".#........#",
        "#.##...#...",
        "#...##....#",
        ".#..#...#.#"

    ]

    return data

def traverse(data, right, down):

    x = 0
    y = 0
    trees = 0

    while y < len(data):
        x += right
        y += down

        if x >= len(data[0]):
            x = x % len(data[0])

        if (y < len(data)) and (data[y][x] == "#"):
            trees += 1

    return trees

def part1(data):

    trees = traverse(data, 3, 1)

    print("Part 1: {}".format(trees))


def part2(data):

    trees = traverse(data, 1, 1)
    trees *= traverse(data, 3, 1)
    trees *= traverse(data, 5, 1)
    trees *= traverse(data, 7, 1)
    trees *= traverse(data, 1, 2)

    print("Part 2: {} ".format(trees))

filename = "../input/03.txt"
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