def val_age():
    year=-1
    while year<0 or year>130:
        year=int(input("enter age in year"))
        if year<0 or year>130:
            print ("your age must be wrong, try agian")
    print ("you have enter a correct age")
    return (year)

