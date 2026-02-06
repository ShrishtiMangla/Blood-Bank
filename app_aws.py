import os

# AWS defaults for EC2 or local AWS access
os.environ.setdefault("AWS_REGION", "us-east-1")
os.environ.setdefault("USERS_TABLE", "BloodBridgeUsers")
os.environ.setdefault("DONATIONS_TABLE", "BloodBridgeDonations")
os.environ.setdefault("REQUESTS_TABLE", "BloodBridgeRequests")
os.environ.setdefault("MESSAGES_TABLE", "BloodBridgeMessages")

from app import app  # noqa: E402


if __name__ == "__main__":
    # In production, run behind a WSGI server (gunicorn/uwsgi)
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False,
        use_reloader=False,
    )
