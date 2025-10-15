users=[
    {
        "idd":1,
        "total" :100,
        "coupon": "P20"   
    },
    {
        "idd":2,
        "total" :300,
        "coupon": "P10"  
    },
    {
        "idd":3,
        "total" :500,
        "coupon": "P40"  
    },
    {
        "idd":4,
        "total" :200,
        "coupon": "P20"  
    }
]

discounts = {  
    "P10" :(0.2 , 0),
    "P20" :(0.5, 0),
    "P40" :(0, 10)
}

for user in users:
    percent , fixed = discounts.get(user["coupon"] , (0,0))
    disc = user["total"] * percent + fixed
    print(f"{user['idd']} paid {user['total']} and got discount for next visit of {disc}")