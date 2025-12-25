question = input('Question: ') 
import random 
answer = random.randint (1,9)
if answer == 1:
  response='Yes-definitely.'
elif answer == 2:
  response='It is decidedly so.'
elif answer == 3:
  response='Without a doubt.'
elif answer == 4:
  response='Reply hazy, try agaain.'
elif answer == 5:
  response='Ask again later.' 
elif answer == 6:
  response='Better not to tell you now.' 
elif answer == 7:
  response='My sources say no.'
elif answer == 8:
  print('Outlook not so good') 
else:
  response='Very doubtful.'   
print('Question: ' + question) 
print('Magic 8-Ball :', + response )


