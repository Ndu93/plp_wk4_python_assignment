# a. File Read & Write Challenge 🖋️: Create a program that reads a file and 
# writes a modified version to a new file.
# # Read from original file
with open("original.txt", "r") as file:
    content = file.read()

# Modify the content (convert to uppercase in this example)
modified_content = content.upper()

# Write to new file
with open("modified.txt", "w") as file:
    file.write(modified_content)

print("File modified and saved successfully!")

