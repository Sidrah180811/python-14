def total(amnt,tip_perc):
    tip= (tip_perc/100)*amnt
    tot= amnt+tip
    tot= round(tot,2)
    print("Please pay $",tot)

amnt= float(input("Enter the bill amount"))
tip_perc = float(input("Enter the tip u wud like to pay"))
total(amnt,tip_perc)
