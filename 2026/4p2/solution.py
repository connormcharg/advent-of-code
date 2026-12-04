barcode = "".join(open(0).read().split())

for period in range(1, len(barcode) + 1):
    colors = {}
    for position, color in enumerate(barcode):
        if color == "?":
            continue
        slot = position % period
        if slot in colors and colors[slot] != color:
            break
        colors[slot] = color
    else:
        print(period)
        break
