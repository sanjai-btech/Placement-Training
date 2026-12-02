import struct

x = float(input())
x = struct.unpack('f', struct.pack('f', x))[0]

print(f"{x:.5f}")
print(f"{x:.4f}")
print(f"{x:.3f}")
print(f"{x:.2f}")
print(f"{x:.1f}")
print(f"{x:.0f}")
