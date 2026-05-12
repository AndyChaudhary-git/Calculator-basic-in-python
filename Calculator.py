"Here is my simple calculator in PYTHON"

a= float( input ("enter  the first number : "))
b= float (input ("enter the second number  : "))
print ("Choose one of the following operations")
print ("1- Addition\n2- Subtarction\n3- Multiplication\n4- Division")

choice =  int (input ("Your choice : "))

match choice:
    case 1 :
        print ("addition is ", float ( a+b))
        
    case 2:
        print ("Subtraction is ", float (a-b))
     
    case 3:
        print ("Multiplication is ", float (a*b))

    case 4:
        print ("Division is ", float (a/b))


    
