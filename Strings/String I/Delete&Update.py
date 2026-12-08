
# String Modifier Program
# Demonstrates string immutability, slicing, and concatenation

# Function to update a character
def update_char(text, pos, new_char):
    if pos < 0 or pos >= len(text):
        return None

    new_text = text[:pos] + new_char + text[pos + 1:]
    return new_text


# Function to delete a character
def delete_char(text, pos):
    if pos < 0 or pos >= len(text):
        return None

    new_text = text[:pos] + text[pos + 1:]
    return new_text


# Main program
print("STRING MODIFIER PROGRAM")
print("=" * 40)

# Get string from user
text = input("Enter a string: ")

print(f"\nOriginal string: {text}")
print(f"Length: {len(text)}")

# Update a character
print("\n--- UPDATE CHARACTER ---")

try:
    pos = int(input("Position to update: "))

    if pos < 0 or pos >= len(text):
        print("Error: Invalid position!")
    else:
        new_char = input("Enter new character: ")

        if len(new_char) != 1:
            print("Error: Please enter exactly one character.")
        else:
            result = update_char(text, pos, new_char)

            print(f"Original string: {text}")
            print(f"Updated string:  {result}")

except ValueError:
    print("Error: Please enter a valid integer.")

# Delete a character
print("\n--- DELETE CHARACTER ---")

try:
    pos = int(input("Position to delete: "))

    result = delete_char(text, pos)

    if result is None:
        print("Error: Invalid position!")
    else:
        print(f"Original string: {text}")
        print(f"Deleted string:  {result}")

except ValueError:
    print("Error: Please enter a valid integer.")

print("\nProgram finished!")
