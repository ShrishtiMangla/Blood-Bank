Run locally using your AWS profile (no Docker).

1. Make sure your AWS credentials exist:
    - ~/.aws/credentials (profile name, default is fine)
    - ~/.aws/config (region)

2. Install dependencies:
   .venv/bin/python -m pip install -r requirements.txt

3. Start the app (auto-creates tables if missing):
   chmod +x scripts/run_local.sh
   ./scripts/run_local.sh

Notes:

- If you want a different profile, set AWS_PROFILE first:
  AWS_PROFILE=your-profile ./scripts/run_local.sh
- SNS is optional. If you have a topic, set BLOOD_REQUEST_SNS_TOPIC_ARN.
