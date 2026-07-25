# -*- coding: utf-8 -*-
"""
Created on Mon Mar  3 14:49:22 2025

@author: pavan
"""
from pyrebase import pyrebase
#import pyrebase.pyrebase as pyrebase


firebaseConfig={
    'apiKey': "AIzaSyC0NfBA48Ls_zsPgSvlN3ecFKy_d3tCd60",
    'authDomain': "face-surveillance-system.firebaseapp.com",
    'projectId': "face-surveillance-system",
    'databaseURL':"https://face-surveillance-system-default-rtdb.firebaseio.com/",
    'storageBucket': "face-surveillance-system.firebasestorage.app",
    'messagingSenderId': "975601623225",
    'appId': "1:975601623225:web:60c57ce3db65fc88b33b68",
    'measurementId': "G-2YWTJNFC3D"
    
    }

firebase=pyrebase.initialize_app(firebaseConfig)
auth=firebase.auth()

def login():
    print ("Log in...")
    email=input ("Enter email:")

    password=input("Enter password:")
    try:
        login=auth.sign_in_with_email_and_password(email,password)
        print("Successfully Logged in!")
    except :
        print("Invalid email or password!")
    return

def signup():
    print ("Sign up...")
    email=input ("Enter email:")

    password=input("Enter password:")
    try:
        user=auth.create_user_with_email_and_password(email,password)
    except :
        print("Email already exists")
    return

ans=input("Are you a new user?[y/n]")

if ans=='n':
    login()
elif ans=='y':
    signup()