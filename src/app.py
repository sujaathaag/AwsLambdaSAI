import json

def lambda_handler(event, context):
    input = event
    print(event)
    print("added my task")
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "RegularPython",
            # "location": ip.text.replace("\n", "")
        }),
    }
