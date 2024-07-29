#!/bin/bash

# PROJECT_PATH="/home/ubuntu/trip"

if [[ -z "$1" ]]; then
  echo "Please provide a command"
  exit 1
fi

if [[ "$1" == "build" ]]
then
  npm run build
fi

if [[ "$1" == "dist" ]]; then
  npm run build
  ssh ubuntu@43.200.44.34 'cp -r /home/ubuntu/dist /home/ubuntu/dist_backup'
  ssh ubuntu@43.200.44.34 'rm -rf /home/ubuntu/dist/*.js /home/ubuntu/dist/*.css'
  tar -czvf dist.tar.gz dist
  scp dist.tar.gz ubuntu@43.200.44.34:/home/ubuntu
  ssh ubuntu@43.200.44.34 'tar -xzvf /home/ubuntu/dist.tar.gz -C /home/ubuntu'
fi

if [[ "$1" == "prod" ]]; then
  ssh ubuntu@43.200.44.34 'cp -r /home/ubuntu/prod /home/ubuntu/prod_backup'
  ssh ubuntu@43.200.44.34 'rm -rf /home/ubuntu/prod/*.js /home/ubuntu/prod/*.css'
  ssh ubuntu@43.200.44.34 'cp -r /home/ubuntu/dist/* /home/ubuntu/prod'
fi

if [[ "$1" != "build" && "$1" != "dist" && "$1" != "prod" ]]; then
  echo "Invalid command"
  exit 1
fi