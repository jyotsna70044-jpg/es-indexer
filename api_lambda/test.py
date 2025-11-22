from lambda_function import lambda_handler


event = {"index": "india"}
resp = lambda_handler(event, None)

print(resp)
# from  lambda_function_2 import lambda_handler
# resp = lambda_handler(event, None)
# print(resp)