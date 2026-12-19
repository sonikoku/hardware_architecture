
A, B, C = 67 , 21, 7

# 67 - 0100 0011
# 21 - 0001 0101
# 7 - 0000 0111

# ¬ = ~ ; ∧ = & ; ∨ = |

ex_1 = (~(A & B)) | (~(A | C))
ex_2 = (A & B) | ((~B) & C)
ex_3 = (A & B) | (~C)

mask = 0b11111111

print(f"№ 1 ---------\n     {ex_1 & mask}\n     {bin(ex_1 & mask)}\n")
print(f"№ 2 ---------\n     {ex_2 & mask}\n     {bin(ex_2 & mask)}\n")
print(f"№ 3 ---------\n     {ex_3 & mask}\n     {bin(ex_3 & mask)}")


