from palette import generate_palette

print("=" * 45)
print("🎨 Random Color Palette Generator")
print("=" * 45)

count = int(input("How many colors? (1-10): "))

palette = generate_palette(count)

print("\nGenerated Palette:\n")

for color in palette:
    print(color)
