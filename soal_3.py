def rotate_left(arr, n):

    print(f"array awal : {arr}")
    print(f"rotasi ke kiri sebanyak {n} kali:\n")

    result = arr.copy()

    for i in range (1, n + 1):
        firts_element = result.pop(0)
        result.append(firts_element)
        print(f"rotasi ke-{i}: {result}")

    return result

array_awal = ['a', 'b', 'c', 'd']
n = 3

hasil_akhir = rotate_left(array_awal, n)
print(f"array akhir: {hasil_akhir}")