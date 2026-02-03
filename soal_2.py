# soal 2 parsing data
import struct

# soal 2 a (float32)
buffer_a = [0x42, 0x48, 0x00, 0x00]
bytes_data = bytes(buffer_a)
float_value = struct.unpack('<f', bytes_data)[0]
print(f"Hasil konversi Big edian float32: {float_value}")

# soal 2 b (int64)
buffer_b = [0x10, 0x27, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00]
bytes_data = bytes(buffer_b)
int_value = struct.unpack('<q',bytes_data)[0]
print(f"Hasil Konversi little edian int64: {int_value}")

# soal 2 c (tesk ASCII)
buffer_c = [19013,21077,19200]
bytes_list = []
for value in buffer_c:
    bytes_list.extend(struct.pack('<H', value))

ascii_text = bytes(bytes_list).decode('ascii', errors='ignore')
print(f"Hasil konversi ASCII: '{ascii_text}'")
