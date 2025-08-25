## b. Error Handling Lab 🧪: Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.


filename = input("Enter filename: ")

try:
    with open(filename, 'r') as file:
        print("File content:")
        print(file.read())
        
except FileNotFoundError:
    print(f"Sorry, '{filename}' doesn't exist! 😢")
    print("Check the spelling and try again.")
    