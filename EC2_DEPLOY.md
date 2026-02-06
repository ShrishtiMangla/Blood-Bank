Minimal EC2 deployment steps.

1. Create an EC2 instance role with DynamoDB and SNS permissions.
2. SSH into the instance and clone your repo.
3. Install dependencies:
   python3 -m venv .venv
   .venv/bin/python -m pip install -r requirements.txt
   .venv/bin/python -m pip install gunicorn

4. Export required environment variables:
   export AWS_REGION="us-east-1"
   export USERS_TABLE="BloodBridgeUsers"
   export DONATIONS_TABLE="BloodBridgeDonations"
   export REQUESTS_TABLE="BloodBridgeRequests"
   export MESSAGES_TABLE="BloodBridgeMessages"
   export FLASK_SECRET_KEY="change-me"
   export BLOOD_REQUEST_SNS_TOPIC_ARN="your-arn" # optional

5. Create tables if needed:
   .venv/bin/python scripts/create_tables.py

6. Run with gunicorn:
   .venv/bin/gunicorn -w 2 -b 0.0.0.0:5000 wsgi:app
