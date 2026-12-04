def main():
    word = input ("Enter the statement you want to convert to lowercase: ")
    if not word:
        print("You did not enter any statement. Please try again.")
        return None
    elif word.islower():
        print("The statement is already in lowercase.")
        return word
    else:
        return lower_case(word)

def lower_case(item):
    try:
        return item.lower()
    except AttributeError:
        print("Input is not a string.Converting to string")
        return str(item).lower()
print(main())