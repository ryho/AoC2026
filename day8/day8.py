def handle_password(lines):

    lines = lines.splitlines()
    print(f"Lines: {lines}")
    seed = lines[0].split("Seed: ")[1]
    start = int(lines[1].split("Password start: ")[1])
    length = int(lines[2].split("Password length: ")[1])
    print(f"Seed: {seed}, Start: {start}, Length: {length}")

    full_length = start -1 + length
    generated_data = seed
    step = 1
    while len(generated_data) < full_length:
        copy_data = generated_data[step-1:step+step-1]
        generated_data = generated_data + copy_data[::-1]
        print(f"Step: {step}, Generated data: {generated_data}")
        step += 1
    return generated_data[start-1:start-1+length]

def handle_password_two(input):
    # this does not work in practice, due to size
    lines = input.splitlines()
    print(f"Lines: {lines}")
    seed = lines[0].split("Seed: ")[1]
    start = int(lines[1].split("Password start: ")[1])
    length = int(lines[2].split("Password length: ")[1])
    print(f"Seed: {seed}, Start: {start}, Length: {length}")
    start += 100000000000000
    # 100,000,000,000,000
    full_length = start -1 + length
    generated_data = seed
    step = 1
    generated_data_len = len(generated_data)
    while len(generated_data) < full_length:
        copy_data = generated_data[0:step+step-1]
        generated_data_len += len(copy_data)
        generated_data = generated_data + copy_data[::-1]
        step += 1
        generated_data = generated_data[step-1:]
    return generated_data[start-1:start-1+length]

test_input = """Seed: abcde
Password start: 60
Password length: 8
"""

print(handle_password(test_input))
print(handle_password_two(test_input))

with open("input.txt") as f:
    data = f.read()
    print(handle_password(data))
    print(handle_password_two(data))
