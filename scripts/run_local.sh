#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

export AWS_REGION="${AWS_REGION:-us-east-1}"
export AWS_PROFILE="${AWS_PROFILE:-default}"
export USERS_TABLE="${USERS_TABLE:-BloodBridgeUsers}"
export DONATIONS_TABLE="${DONATIONS_TABLE:-BloodBridgeDonations}"
export REQUESTS_TABLE="${REQUESTS_TABLE:-BloodBridgeRequests}"
export MESSAGES_TABLE="${MESSAGES_TABLE:-BloodBridgeMessages}"

export FLASK_SECRET_KEY="${FLASK_SECRET_KEY:-change-me}"

export USE_AWS="${USE_AWS:-false}"

if [[ "${USE_AWS}" == "true" || "${USE_AWS}" == "1" || "${USE_AWS}" == "yes" ]]; then
	export AWS_REGION="${AWS_REGION:-us-east-1}"
	export AWS_PROFILE="${AWS_PROFILE:-default}"
	export USERS_TABLE="${USERS_TABLE:-BloodBridgeUsers}"
	export DONATIONS_TABLE="${DONATIONS_TABLE:-BloodBridgeDonations}"
	export REQUESTS_TABLE="${REQUESTS_TABLE:-BloodBridgeRequests}"
	export MESSAGES_TABLE="${MESSAGES_TABLE:-BloodBridgeMessages}"

	.venv/bin/python scripts/create_tables.py
fi

.venv/bin/python app.py
