"""
left shift(<<) - shift to left
right shift(>>) - shift to right
"""

print(10<<2)
print(0b101000)
#10 bin value - 00001010
#left shift 2 times means left side 2 values will be deleted
#Remaining 001010 add 2 zeroes to right now to make it 8 bits -- ie 00101000 - => 40


print(10>>2)
print(0b10)
#10 bin value - 00001010
#right shift 2 times means right side 2 values will be deleted(i.e right end 10 gets deleted)
#Remaining 000010 add 2 zeroes to left now to make it 8 bits -- ie 00000010- => 2