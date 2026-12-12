# inFp = None
# inStr = ""

# inFp = open("C:\\Users\\Admin\\Documents\\data1.txt", "r", encoding="utf-8")

# for line in inFp:
#     print(line, end="")

# inFp.close()




outFp = None
outStr = ""

outFp = open("C:\\Users\\Admin\\Documents\\data2.txt", "w", encoding="utf-8")

while True:
    outStr = input("내용을 입력하세요. : ")
    if outStr != "":
       outFp.write(outStr + "\n")
    else:
        break

outFp.close()
print("---정상적으로 파이렝 씀---")