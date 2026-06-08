file = open("insulingene.txt")
sequence=file.read()
sequence=sequence.replace("\n","")
length=len(sequence)

a=sequence.count("A")
t=sequence.count("T")
g=sequence.count("G")
c=sequence.count("C")

gc=((g+c)/length)*100

print("length:",length)
print("A:",a)
print("T:",t)
print("G:",g)
print("C:",c)
print("GC Content:", round(gc,2),"%")