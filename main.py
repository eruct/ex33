height = int(input("Введите высоту кроны: "))

# Крона
for i in range(height):
    spaces = height - i - 1
    stars = 2 * i + 1
    print(' ' * spaces + '*' * stars)

# Ствол
trunk_width = 3
trunk_height = height // 2
spaces_before_trunk = height - trunk_width // 2 - 1

for _ in range(trunk_height):
    print(' ' * spaces_before_trunk + '|' * trunk_width)