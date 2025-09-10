score = 95

if score >= 101:
   print ("please verify your grade again")
   exit ()
   
if score >= 90:
    Grade = "A"
elif score >= 80:
    Grade = "B"
elif score >= 70:
    Grade = "C"   
elif score >= 60:
    Grade = "D"
else :
    Grade = "F"

print("Grade", Grade)