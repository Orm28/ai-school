from router import cost
assert abs(cost(2000,500,2,10)-.009)<1e-10
print(cost(2000,500,2,10))