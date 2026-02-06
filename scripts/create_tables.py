import os

import boto3
from botocore.exceptions import ClientError


def get_resource():
    region = os.environ.get("AWS_REGION", "us-east-1")
    endpoint_url = os.environ.get("AWS_DYNAMODB_ENDPOINT_URL")
    return boto3.resource("dynamodb", region_name=region, endpoint_url=endpoint_url)


def table_exists(client, name):
    try:
        client.describe_table(TableName=name)
        return True
    except client.exceptions.ResourceNotFoundException:
        return False
    except ClientError:
        raise


def create_table(dynamodb, name, hash_key):
    table = dynamodb.create_table(
        TableName=name,
        AttributeDefinitions=[{"AttributeName": hash_key, "AttributeType": "S"}],
        KeySchema=[{"AttributeName": hash_key, "KeyType": "HASH"}],
        BillingMode="PAY_PER_REQUEST",
    )
    table.wait_until_exists()


def main():
    dynamodb = get_resource()
    client = dynamodb.meta.client

    tables = [
        (os.environ.get("USERS_TABLE", "BloodBridgeUsers"), "user_id"),
        (os.environ.get("DONATIONS_TABLE", "BloodBridgeDonations"), "donation_id"),
        (os.environ.get("REQUESTS_TABLE", "BloodBridgeRequests"), "request_id"),
        (os.environ.get("MESSAGES_TABLE", "BloodBridgeMessages"), "message_id"),
    ]

    for name, hash_key in tables:
        if table_exists(client, name):
            print(f"Table exists: {name}")
            continue
        print(f"Creating table: {name}")
        create_table(dynamodb, name, hash_key)


if __name__ == "__main__":
    main()
