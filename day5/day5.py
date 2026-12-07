# 12:49PM
def generate_more_indexes(count, index_sets):
    new_indexe_sets = []
    for i in range(count):
        for j in index_sets:
            if j is not None:
                new_list = j.copy()
                new_list.append(i)
                new_indexe_sets.append(new_list)
    return new_indexe_sets

def generate_indexes(count):
    return [[i] for i in range(count)]

def generate_three_indexes(count):
    index_sets = generate_indexes(count)
    index_sets = generate_more_indexes(count, index_sets)
    return generate_more_indexes(count, index_sets)

def handle_button_sequence(clicks, buttons):
    total = 0
    for i in clicks:
        button = buttons[i]
        if button == "bksp":
            total //= 10
        elif button == "oct":
            total = int(f"{total:o}")
        elif button[0] == "*":
            total *= int(button[1:])
        elif button[0] == "/":
            total //= int(button[1:])
        elif "->" in button:
            total_str = str(total)
            total_str = total_str.replace(button[0], button[3])
            total = int(total_str)
        else:
            total *= 10
            total += int(button)
    return total

def handle_buttons(buttons):
    buttons=buttons.replace("\n","").replace("[","").replace("]","").split(" ")

    index_sets = generate_three_indexes(len(buttons))

    all_values = set()
    for i_set in index_sets:
        total = handle_button_sequence(i_set, buttons)
        all_values.add(total)
    print(all_values)
    return sum(all_values)

def handle_buttons2(buttons):
    buttons=buttons.replace("\n","").replace("[","").replace("]","").split(" ")

    index_sets = generate_indexes(len(buttons))

    all_values = set()
    while True:
        all_new_values = set()
        for j,i_set in enumerate(index_sets):
            total = handle_button_sequence(i_set, buttons)
            if total in all_new_values:
                index_sets[j]=None
            elif total in all_values:
                index_sets[j]=None
            elif len(str(total))>4:
                index_sets[j]=None
            else:
                all_new_values.add(total)
        if len(all_new_values)==0:
            break
        all_values.update(all_new_values)
        index_sets = generate_more_indexes(len(buttons),index_sets)

    return sum(all_values)


example_input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
print(handle_buttons2(example_input))

with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(handle_buttons2(content))