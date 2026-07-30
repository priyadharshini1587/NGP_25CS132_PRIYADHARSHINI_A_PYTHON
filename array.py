lst=[100,"welcome",1234,True]
print(lst)
l=[1,2,3,4,5,1]
print(l)
print(l[2])
l.append("python")
print(l)
l.insert(2,"list")
l.remove(1)
print(l)
l.extend(["flask","mongodb","mysql"])
print(l)
print(l+["selenium","reactjs"])
del l[2]
print(l)
print(l.count("flask"))
lst1=l.reverse()
print(lst1)
print(lst)
print(l[:5])

t=("python","flask","django","html","python")
print(t)
print(t[2])
print(t[::-1])
l=list(t)
l.extend(["javascript"])
tup=tuple(l)
print(tup)
for i in tup:
    print(i)
for i in range(len(tup)):
    print(tup[i])

s={"python","mongodb","flask","html","python"}
print(s)
s1={"python","javascript","css","mongodb"}
s2=s.union(s1)
s3=s.intersection(s1)
s4=s.difference(s1)
s5=s.symmetric_difference(s1)

d={"rollno":101,"stname":"abc","rank":1,"mark":98.49,"stname":"def"}
print(d.keys())
print(d.values())
print(d.items())
print(d["mark"])
d["mark"]=99.43
print(d)

res=lambda x,y,z:x+y+z
print(res(6,9,8))
res1=lambda st:st.upper()
print(res1("python"))
m=["python","hmtl","css"]
for i in m:
    print(i.upper())
m1=[]
for i in m:
    m1.append(i.upper())
print(m1)
m2=list(map(lambda st:st.upper(),m))
print(m2)

