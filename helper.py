def read_line(filename):
        with open(f"data\\{filename}") as file:
            return file.readlines()
