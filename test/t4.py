import re
s = input()
pattern = re.compile(r'([a-zA-Z])(\d{1,2})')
result = []
for letter, count in pattern.findall(s):
    result.append(letter * int(count))
print(''.join(result))