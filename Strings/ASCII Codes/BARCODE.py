def itemPrice(barcode):
    # List to append the maximum digit from each ASCII code
    li = []

    for i in barcode:
        n = ord(i)

        # Find the maximum digit of the ASCII code
        if n // 10:
            maxi = 0
            while n > 0:
                if n % 10 > maxi:
                    maxi = n % 10
                n = n // 10
            li.append(maxi)
        else:
            li.append(n)

    # Return the sum of list items
    return sum(li)


barcode = input("Enter barcode: ")
print(itemPrice(barcode))
