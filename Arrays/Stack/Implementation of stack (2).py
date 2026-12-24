# Python linear time solution for stock span problem

def calculateSpan(price, S):
    n = len(price)
    if n == 0:
        return

    st = []
    st.append(0)

    S[0] = 1

    for i in range(1, n):
        while len(st) > 0 and price[st[-1]] <= price[i]:
            st.pop()

        S[i] = i + 1 if len(st) == 0 else (i - st[-1])
        st.append(i)


def printArray(arr, n):
    for i in range(0, n):
        print(arr[i], end=" ")


price = [10, 4, 5, 90, 120, 80]
S = [0 for i in range(len(price))]

calculateSpan(price, S)

printArray(S, len(price))
