def main():
    while  True:
        greeting =input("Ente a greeting: ").strip().lower()
        if greeting:
            break

    if greeting.startswith("hello"):
        print("$0")
    elif greeting.startswith("h"):
        print("$20")
    else:
        print("$100")

if __name__ == "__main__":
    main()
