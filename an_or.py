has_vip=True
has_ticket=False

if has_ticket and has_vip:
    print('you are on vip admision')
elif has_ticket:
    print('you are on standard admision')

if has_ticket or has_vip:
    print('you are on vip admision')
elif has_ticket:
    print('you are on standard admision')
else:
    print('go back')
