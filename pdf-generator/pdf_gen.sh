#!/bin/bash

SCRIPT_DIR="$(dirname "${BASH_SOURCE:-$0}")"
echo 'Start to Generate pdf ....'
echo '    Generate zh pdf ....'
python  $SCRIPT_DIR/main.py -c zh-config.json
echo '    Generate en pdf ....'
python  $SCRIPT_DIR/main.py -c en-config.json
echo 'Success to Generate pdf ....'


