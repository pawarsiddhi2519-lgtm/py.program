text=input("Enter text:")
with open("sample.txt","W") as f:f.write(text)
with open("sample.txt") as f:print(f.read())