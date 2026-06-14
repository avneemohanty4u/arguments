def total_cal(billamt,tipperc):
    return (tipperc*0.01*billamt)+billamt
billamt=150
tipperc=20
print(total_cal(billamt,tipperc))