import time

def filter(type, *numbers):
    if type == "odd":
        result = [number for number in numbers if number % 2 != 0]
    elif type == "even":
        result = [number for number in numbers if number % 2 == 0]
    else:
        print("pilih odd atau even")
        return

    return result

def main():

    print("-" * 20)
    print("Filter Odd & Even")
    print("-" * 20)
    print("")


    while(True):
        typeFilter = input("Odd / Even : ")
        minNumber = input("Minimal : ")
        maxNumber = input("Maksimal : ")
        print("")

        if typeFilter.lower() in ("odd","even") and minNumber.isdigit() and maxNumber.isdigit():
            minNumber = int(minNumber)
            maxNumber = int(maxNumber)

            if minNumber >= maxNumber:
                print("angka minimal tidak boleh lebih kecil atau sama dengan angka maksimal")
                continue
            break

        print("input tidak valid, silahkan mengisi ulang kembali \n")

    print("")

    print("Mohon tunggu beberapa saat .... \n")
    time.sleep(5)

    result = filter(typeFilter, *range(minNumber, maxNumber + 1))
    print(result)


if __name__ == "__main__":
    main()


