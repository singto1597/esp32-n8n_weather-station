#!/usr/bin/env bash
# pull_all.sh – Automated Zero-Downtime deployment for Classroom Management System
# Make sure to:  chmod +x pull_all.sh

set -euo pipefail

# 1) Load environment variables from .env (ignoring comments, exporting them)
if [[ -f .env ]]; then
    set -a
    source .env
    set +a
else
    echo "ERROR: .env file not found in the project root"
    exit 1
fi

# 2) Determine current branch
CURRENT_BRANCH=$(git rev-parse --abbrev-ref HEAD)
echo "Current branch : $CURRENT_BRANCH"

# 3) Compute IMAGE_TAG from short git hash
IMAGE_TAG=$(git rev-parse --short HEAD)
echo "IMAGE_TAG      : $IMAGE_TAG"

# 4) Create or update frontend/.env so that frontend build can access variables
cp .env frontend/.env

# 5) Build Docker images with the `IMAGE_TAG`
echo "Building backend image..."
docker build \
    --build-arg IMAGE_TAG="$IMAGE_TAG" \
    -t "backend:${IMAGE_TAG}" \
    ./backend

echo "Building frontend image..."
docker build \
    --build-arg IMAGE_TAG="$IMAGE_TAG" \
    -t "frontend:${IMAGE_TAG}" \
    ./frontend

# 6) Deploy the stack using the application compose file
#    The stack name is derived from ENV_NAME (must be set in .env)
export STACK_NAME="${ENV_NAME}_app"
echo "Deploying stack ${STACK_NAME}..."

docker stack deploy \
    -c docker-compose.app.yml \
    "${STACK_NAME}"

echo "Deployment completed successfully."
