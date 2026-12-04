barcodes = open(0).read().splitlines()
total = 0

for barcode in barcodes:
    for period in range(1, len(barcode) + 1):
        colors = [None] * period
        for position, color in enumerate(barcode):
            if color == "?":
                continue
            slot = position % period
            if colors[slot] is not None and colors[slot] != color:
                break
            colors[slot] = color
        else:
            total += period
            break

print(total)
