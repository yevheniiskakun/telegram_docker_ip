#!/usr/bin/env bash
echo "Stoping bot container"
docker stop telegram_docker_ip-telbot-1
echo "Bot container was stopped"

docker rm telegram_docker_ip-telbot-1
echo "Bot container was removed"

docker build . -t dockerbot:latest
echo "Image was built"

docker compose up -d
echo "New container started"