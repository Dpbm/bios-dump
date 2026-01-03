#!/usr/bin/env bash

set -e
sudo flashrom \
  -p linux_spi:dev=/dev/spidev0.0,spispeed=500k \
  -r dump.bin
