"""
Bitwise and(&)
Bitwise or(|)
Bitwise XOR(^) -> If both bits are different result is 1, else result is 0
Bitwise compliment(~) -> -(n+1)
"""
print("----Bitwise and(&)-----")
print(bin(16))
print(bin(18))
print(16 &18)

print("----Bitwise or(|)-----")
print(bin(16))
print(bin(18))
print(16 | 18)


print("----Bitwise xor(^)-----")
print(bin(16))
print(bin(18))
print(bin(16 ^ 18))#0b00010
print(16 ^ 18) #2

print("----Bitwise compliment(~)-----")
print(~16) # -(n+1) =>result is -(16+1) = -17
print(~(-4)) # -(-4+1) ==> -(-3) ==> 3


