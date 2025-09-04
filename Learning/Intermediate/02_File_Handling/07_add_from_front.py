if __name__ == "__main__":
    try:
        filename = input("Enter the filename: ")
        new_content = input("Enter adding data")
        existing_content=""

        try:
            with open(filename, 'r') as f:
                existing_content = f.read()
        except  Exception as e:
            print(f"Error while reading file {e} ")

        content_to_write = new_content + existing_content

        try:
            with open(filename, 'w') as f:
                f.write(content_to_write)
                print(f"Content successfully prepended to {filename}.")

        except Exception as e:
            print(f"Error while writing to the file: {e}")

    except Exception as e:
        print(f"General error: {e}")

    else:
        print("File handling completed successfully.")
