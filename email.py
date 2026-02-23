emails=['a@gmail.com','b@gmail.com',"c@gmail.com"]
message='hi there my name is suhail mohamed suhail '
notify=[]
for i in emails:
    notify.append(message)

new_dict=(dict(zip(emails,notify)))
print(new_dict)