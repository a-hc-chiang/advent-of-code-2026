from collections import Counter
from parser import read_numeric_text_file

input = read_numeric_text_file("../inputs/day1_part1.txt")
freq_map = Counter(input).most_common()

# part 1
top_three = freq_map[:3]
res_part1 = 1
for pair in top_three: 
  res_part1 *= pair[0]
print(res_part1)

# part 2
bottom_three = freq_map[-3:]
res_part2 = 1
for pair in bottom_three:
  res_part2 *= pair[0]
print(res_part2)

# Part 1 + 2 accepted
