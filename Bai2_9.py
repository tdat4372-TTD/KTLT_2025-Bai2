print("Sinh vien: Tran Tien Dat")
print("Ma so SV : 245752021610015")
print("###########################")
#################################
s = input("Enter a string: ")
d = {}

for ch in s:
    d[ch] = s.count(ch)

print(d)
