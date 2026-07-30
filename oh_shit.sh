#!/usr/bin/env bash
# oh_shit.sh – Emergency hot-rollback to the previous working images
# Make sure to:  chmod +x oh_shit.sh

set -euo pipefail

echo "!!! Performing emergency rollback !!!"

# 1) Load .env (required for ENV_NAME later)
if [[ -f .env ]]; then
    set -a
    source .env
    set +a
else
    echo "ERROR: .env file not found in the project root"
    exit 1
fi

# 2) Reset git one commit back (preserve current working tree)
git reset --hard HEAD~1
echo "Git reset to HEAD~1 (previous commit)"

# 3) Recalculate IMAGE_TAG based on the *new* HEAD
IMAGE_TAG=$(git rev-parse --short HEAD)
echo "New IMAGE_TAG : $IMAGE_TAG"

# 4) Rebuild the images with the rollback hash
cp .env frontend/.env

echo "Rebuilding backend image..."
docker build \
    -t "backend:${IMAGE_TAG}" \
    ./backend

echo "Rebuilding frontend image..."
docker build \
    -t "frontend:${IMAGE_TAG}" \
    ./frontend

# 5) Forcefully re‑deploy the stack
export STACK_NAME="${ENV_NAME}_app"
echo "Forcefully re‑deploying stack ${STACK_NAME}..."

docker stack deploy \
    -c docker-compose.app.yml \
    "${STACK_NAME}"

echo "Rollback completed. Stack should now use images tagged ${IMAGE_TAG}."
