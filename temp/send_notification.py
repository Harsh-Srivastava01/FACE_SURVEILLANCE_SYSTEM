#Import the client from the provider's library
from twilio.rest import Client
    
#Set up the credentials
account_sid = "AC12b192a716fbe791d9bf5052d93f3719" #Replace with your Account SID
auth_token = "bfcac5d0b4b753919a334388e94c0473" #Replace with your auth token
client = Client(account_sid, auth_token)
name="pavan"
location="prayagreaj"
time="12345"
#Create a message
message = client.messages.create(
        body=name+"  individual has been detected by the surveillance system. Immediate action is required. Location:-"+location+" Time: "+time+" Please respond quickly. This may be a critical situation.",
        from_="+15075954267", #Replace with your Twilio phone number
        to="+919919252815" #Replace with the recipient's phone number
    )
    
print(message.sid)