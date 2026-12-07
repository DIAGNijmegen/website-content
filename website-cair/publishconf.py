#!/usr/bin/env python
# -*- coding: utf-8 -*- #
from __future__ import unicode_literals

# This file is only used if you use `make publish` or
# explicitly specify it as your config file.

import os
import sys
sys.path.append(os.curdir)
from pelicanconf import *

# TODO: replace with https://cairnijmegen.nl
SITEURL = 'https://www.diagnijmegen.nl' #'for master: https://www.diagnijmegen.nl' for dev: https://diagnijmegen-dev.netlify.app
IMGURL =  'https://assets.diagnijmegen.nl'
RELATIVE_URLS = False

FEED_DOMAIN = SITEURL
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

DELETE_OUTPUT_DIRECTORY = True
OUTPUT_RETENTION = [".git"]
#GOOGLE_ANALYTICS = 'UA-106053666-1'
