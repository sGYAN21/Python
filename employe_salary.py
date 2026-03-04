grade=(input("enter the Grade of faculty  "))
exp=int(input("Enter the experience in institute "))
month=input("Enter the month  ")
nod=int(input("Enter the number of days  "))
l1=['january','march','may','december','october','july','august']
p=40300*12
asp=35000*12
r=28000*12
ap=25000*12

if (grade=='p'):
    bs=40300
    da=bs*.35
    hra=bs*.15
    agp=10000
    sal=bs+da+hra+agp
    gs=sal(1+.1)**exp
    if(bs<=500000):
        tax=.1*bs
    elif(bs>500000 or bs<=700000):
        tax=.15*bs
    elif(bs>700000 or bs<=900000):
        tax =.2*bs
    else:
        tax=.25*bs
    tpm=tax/12

    netsal=gs-tpm
    if month in l1:
        exp=nod*()
    