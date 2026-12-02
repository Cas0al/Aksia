f=open("время на слона.txt")
su=0
while True:
    s=f.readline().replace("\n","")
    if s=="":
        break
    su+=float(s)
print(su/60)
