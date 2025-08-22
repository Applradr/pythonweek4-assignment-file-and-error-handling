
#creating a new file and writing into it.
file = open('notes.pdf', 'w')
file.write('HELLO. My name is Margaret and am exciteded about learning Python and software eng.')
file.close()

# reading a file and creating amodified version.

with open('example.txt', 'a') as file:
    file.write('This is a best practice for appending and reading into a file. using with helps so that u dont use the file.close method.\n')



# Error Handling Lab 🧪

while True:
    filename = input("Enter the filename you want to open: ")

    try:
        # Try opening the file in read mode
        with open(filename, "r") as file:
            content = file.read()
            print("\nFile Contents:\n")
            print(content)
        break   # exit loop if successful

    except FileNotFoundError:
        print("❌ Oops! File not found. Try again.")

    except PermissionError:
        print("❌ You don’t have permission to read this file.")

    except Exception as e:
        print("❌ Something went wrong:", e)
