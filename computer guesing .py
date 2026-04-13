pc_choices={"rock","paper","scizors"}
cpu_choice= "rock"
while True:
   
   # guess=(input("lets play rock, paper,scizors what do you choose"))
   guess='rock'
   pc_choices=range(3)
   print(guess)
   if guess==cpu_choice:
      print("well done")
   else:
      print("you lost")
  
      
