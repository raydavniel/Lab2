def calculateBMI(height, weight):
    print("Height = " + str(height) )
    print("Weight = " + str(weight) )

def BMIcalculator(height, weight):

    myData = 0

    bmi = weight/(height*height)
    print("BMI: "+ str(bmi))

    if bmi < 18.5:
        print("BMI Range: Under Weight")
        myData = -1
    elif bmi < 25.0:
        print("BMI Range: Normal Weight")
        myData = 0
    elif bmi > 25.0:
        print("BMI Range: Over Weight")
        myData = 1

    return myData
    

calculateBMI(weight=57, height=1.73)

BMIcalculator(weight=57,height=1.73)