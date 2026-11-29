product={
    "name":"rice",
    "price":45,
    "catagory":"grain"
}
import json as j
data=j.dumps(product)
product=j.loads(data)
print(product["name"])
print(product["price"])