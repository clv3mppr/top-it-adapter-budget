items=[('video',29999,35000),('audio',5290,6000),('network',890,3000)]
for name,price,limit in items:
    assert 0 < price <= limit
    print(f'{name}: price={price}, limit={limit}, reserve={limit-price}')
total=sum(price for _,price,_ in items)
limit=sum(limit for _,_,limit in items)
assert total==36179 and limit-total==7821
print(f'Total={total}; combined limit={limit}; reserve={limit-total}')
print('Recorded prices only; delivery excluded. Network card is listed to order.')
