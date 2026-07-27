# -*- coding: utf-8 -*-
"""
Created on Wed Apr 23 22:50:29 2025

@author: pavan
"""

#Import the client from the provider's library
from twilio.rest import Client

#Set up the credentials
def notification(latitude,longitude,location,name,time):
    account_sid = "AC0c6465b100eeedf12609b101072502a0"#AC12b192a716fbe791d9bf5052d93f3719" #Replace with your Account SID
    auth_token = "46141d8f49d0d0749237c4b81ce7e8f3"#bfcac5d0b4b753919a334388e94c0473" #Replace with your auth token
    client = Client(account_sid, auth_token)
    
    long=str(longitude)
    lati=str(latitude)
        
    #Create a message
    message = client.messages.create(
            body=name+"  individual has been detected by the surveillance system. Immediate action is required. Location:-"+location+" Latitude :- "+lati+" Longitude:- "+long+" Time: "+time+" Please respond quickly. This may be a critical situation.",
            from_="+15673392617",#+15075954267", Replace with your Twilio phone number
            to="+919580018565"#+919919252815" #Replace with the recipient's phone number
        )
        
    print(message.sid)