testInput = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

def handle_barcode(barcode):
    found_pattern = ""
    for i in range(1,len(barcode)+1):
        pattern = ['?']*i
        for j,c in enumerate(barcode):
            pattern_index = j%i
            if c != '?' and pattern[pattern_index] == "?":
                pattern[pattern_index] = c
            if c != '?' and pattern[pattern_index] != c:
                break
        else:
            found_pattern = pattern
            break
    return len(found_pattern)

def handle_barcodes(barcodes):
    return sum(handle_barcode(barcode) for barcode in barcodes.splitlines())

def handle_barcodes2(barcode):
    barcode = barcode.replace("\n","")
    return handle_barcode(barcode)

print(handle_barcodes(testInput))
print(handle_barcodes2(testInput))

with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(handle_barcodes(content))
    print(handle_barcodes2(content))