from pyscript import document, display

#Addition and Division with Conditional Statements
#def = defines the function adding numbers and e = event
def adding_numbers(e): 
    num1 = float(document.getElementById("input").value)
    num2 = float(document.getElementById("input2").value)
    #num1 and num2 are variables that store the values obtained from the input boxes in the html file
    #float = converts the values obtained from the input boxes into decimal numbers

    result = num1 + num2 
    #result is a variable that stores the value of num1 + num2
    result2 = result / 2
    #result2 is a variable that stores the value of result divided by 2
    
    if result2 >= 75:
        message = f"Your average is: {result2:.2f} You passed!✅✅✅"
        #conditional statement to check if the average is greater than or equal to 75
        #:.2f = formats the value to 2 decimal places
    else:
        message = f"Your average is: {result2:.2f} You failed.❌❌❌"
        #conditional statement to check if the average is less than 75
        #:.2f = formats the value to 2 decimal places
    
    display(message, target="output1")
    #displays the value of message in the output box in the html file