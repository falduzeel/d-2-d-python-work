items = []
print("Enter items (empty line to paginate):")

while True:
    item = input("> ")
    if not item: break
    items.append(item)

print("\nYour List:")
page_size = 4

for page in range(0, len(items), page_size):
    print(f"\n--- Page {page//page_size + 1} ---")
    for i, item in enumerate(items[page:page+page_size], page+1):
        print(f"{i:2d}. {item}")