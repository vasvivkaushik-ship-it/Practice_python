def main():
    try:
        a= int(input("Enter a number: "))
        print(a)
        return a
    except Exception as e:
        print("Invalid")
    finally:
        print("Very Bad")
main()