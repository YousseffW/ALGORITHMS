def insertionSort(arr):
    x=0
    s=0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1
        while j >=0 and key < arr[j] :
                arr[j + 1] = arr[j]
                j -= 1
                s += 1
        arr[j + 1] = key
        s+=1
    return arr, x, s 
if __name__ == "__main__":
    arr = [5,10,3,2,4,11,9,20,100]
    sorted_arr, x, s = insertionSort(arr)
    print("Sorted array is:", sorted_arr)
    print("Number of comparisons:", x)
    print("Number of shifts:", s)