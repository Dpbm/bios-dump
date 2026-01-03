#!/usr/bin/env bash


set -e
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3 python3-pip python3-venv flashrom

VENV_DIR="./dump"

if [ ! -d $VENV_DIR ]; then
	echo "creating venv..."
	mkdir -p $VENV_DIR
	python3 -m vev $VENV_DIR
fi

source $VENV_DIR/bin/activate
pip install -r requirements.txt
