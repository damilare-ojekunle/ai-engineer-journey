lst = [2, 1, 5, 1, 3, 8]

# def sliding_window(elements,window_size):
#     if len(elements) <= window_size:
#         return elements
#     for i in range

def max_sum(arr,k):
    window_sum = sum(arr[:k])
    print(window_sum)
    max_sum = window_sum
    for i in range(k,len(arr)):
        window_sum += arr[i] -arr[i-k]
        max_sum = max(max_sum, window_sum)
    return max_sum


print(max_sum(lst,3))