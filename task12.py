# Task 12: File Handling with Exceptions

try:
    # Ask user to enter a file path
    file_path = input("Enter the file path: ")
    
    # Try to open the file in read mode
    file = open(file_path, "r")
    
    # Read the content and print it
    content = file.read()
    print("File content:\n", content)
    
    # Close the file
    file.close()

except FileNotFoundError:
    # This runs if the file does not exist
    print("Error: File not found")

except PermissionError:
    # This runs if we don't have permission to read the file
    print("Error: Permission denied")

except IsADirectoryError:
    # This runs if the path is a directory, not a file
    print("Error: This is a directory, not a file")

finally:
    # This runs no matter what, always
    print("Task completed")