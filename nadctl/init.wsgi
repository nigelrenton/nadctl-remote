#!/bin/python3

import sys

sys.path.insert(0, "/var/www/nadctl/env/lib/python3.13/site-packages")
sys.path.insert(0, "/var/www/nadctl/app")
sys.path.insert(0, "/var/www/nadctl/python")

from main import app as application