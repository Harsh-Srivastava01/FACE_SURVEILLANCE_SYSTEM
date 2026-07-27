# -*- coding: utf-8 -*-
"""
Created on Sun May  4 21:14:59 2025

@author: harsh
"""

from twilio.rest import Client

account_sid = "AC72a3406d48925d083a990762d8367c21"
auth_token = "9b5f135d8d250e42e4397a1a2ea4e71d"

client = Client(account_sid, auth_token)

try:
    message = client.messages.create(
        body="Test message from Python!",
        from_="+19785747866",  # Your Twilio phone number
        to="+919580018565"     # Your phone number
    )
    print("✅ Message sent:", message.sid)
except Exception as e:
    print("❌ Error:", e)
