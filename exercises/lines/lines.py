import sys
def main():
    if len(sys.argv) < 2 :
        sys.exit("Too few arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many arguments")
    if  not sys.argv[1].endswith(".py"):
        sys.exit("This is not a code")
        
    

    try:
        with open(sys.argv[1], "r") as file:
            lines = file.readlines()

    except FileNotFoundError:
        sys.exit("File does not exist")

    count = 0
    for line in lines:
        n_line = line.lstrip()
        if n_line == "" or n_line.startswith("#"):
            continue
        else:
            count += 1

    print(count)
        
        


if __name__ == "__main__":
    main()