"""
You're building a smart thermostat alert system:
    * if he device_status is "active"
            #And temperatur > 35 ->warn :"High temperature alert"
            # else "Temperature Normal"
    if device is off -> "Device is Offline"
"""
device_status = "active"
temperature = 30
if device_status == "active":
    if temperature > 35:
        print("High Temperature")
    else:
        print("Temperature is normal")
else:
    print("Device is Offline")
