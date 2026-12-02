#rmi client
import xmlrpc.client

# Connect to the server
proxy = xmlrpc.client.ServerProxy("http://localhost:5000/")

print("Connected to RMI-like Server")

# Input values
a = 20
b = 10

# Invoke remote methods
print("Addition:", proxy.add(a, b))
print("Subtraction:", proxy.subtract(a, b))
print("Multiplication:", proxy.multiply(a, b))
print("Division:", proxy.divide(a, b))