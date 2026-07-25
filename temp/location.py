# -*- coding: utf-8 -*-
"""
Created on Wed Apr 23 23:01:30 2025

@author: pavan
"""

import geocoder

g = geocoder.ip('me')

if g.ok:
    latitude = g.latlng[0]
    longitude = g.latlng[1]
    print(f"Latitude: {latitude}, Longitude: {longitude}")
    address = g.address
    print(f"Address: {address}")
else:
    print("Unable to get location.")