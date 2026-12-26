
import win32com.client
engine = win32com.client.Dispatch('SAPI.SpVoice')
while True:
  
  info = input('YOU:' )
  clean_info = info.strip().lower()
  if clean_info == 'what is your name':
    text = "My name is Super AI , What can I help you"
    print('AI:',text)
    engine.Speak(text)
   
  elif clean_info == "who are you":
      text = "I am a SLL (Large Language Modal) and I give your questions answer"
      print('AI:',text)
      engine.Speak(text)
     
  elif clean_info == "hello" :
       text = "Hello Sir, What can I help you:" 
       print('AI:', text)
       engine.Speak(text)

  elif clean_info == "you love india":
      text = "Yes , I love India! it is a great country, but many people still do notunderstand their responsibility.  Instead of keeping India clean, some people throw garbage everywhere and harm innocent animals. We should protect animals ands keep our india clean and green." 
      print('AI:', text)
      engine.Speak(text)
     
  elif clean_info == 'Where are you live':
      text = "I live inside my owner Rishabh Chandra 's computr and my owner live in Sitamarhi,Bihar,India.:" 
      print('AI:', text)
      engine.Speak(text)
  elif clean_info == 'Where are you leave':
      text = "I live inside my owner Rishabh Chandra 's computr and my owner live in Sitamarhi,Bihar,India.:"
      print("AI:", text)
      engine.Speak(text)


  elif clean_info == 'calculator':
      
     while True:

          print('Simple Calculator is ready for work:')
          num1 = (input("Enter First no: "))
          if num1 == "stop":
             print('Bye Sir')
             engine.Speak("Bye Sir ")
             break
          num1 = int(num1)
          num2 = int(input("Enter Second no: "))
          Symbol =  input("Enter Symbol like- +,-,*,/ : " )
          if Symbol == '+':
             ans = num1 + num2
             print("Ans:",ans)
             engine.Speak(ans)
          elif Symbol == '-':
             ans = num1-num2
             print("Ans:",ans)
             engine.Speak(ans)
          elif Symbol == '*':
            ans = num1*num2
            print('Ans:',ans)
            engine.Speak(ans)
          elif Symbol == '/':
             ans = num1/num2
             print("Ans:",ans)
             engine.Speak(ans)
    
         
          else:
             print('Wrong Symbol')
             engine.Speak("Wrong Symbol Sir")
       
  elif clean_info == "bye":
      print("Bye Sir, Have a nice day:")
      engine.Speak("Bye Sir, Have a nice day")
      break
  else:
    
      text = 'I do not understand and I do not have information'
      print("AI:", text)
      engine.Speak(text)
      
      
 

  