import re 
txt = input('Enter the contact no.: ')
res = re.search('[8-9]{1}+[0-9]{9}',txt)
if res:
    print('Valid')
else:
    print('Not valid')