#!/usr/bin/env python3
"""Read-only S3 listing: objects and incomplete multipart uploads under acceptance/f2180-. Key set 2 is read in-process from ~/Documents/creds.txt and never printed."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import s3_servers as servers
key = secret = None
for line in (Path.home() / 'Documents/creds.txt').read_text().split('\n'):
    parts = line.split()
    if len(parts) == 2 and re.fullmatch(r'AKIA[A-Z0-9]{16}', parts[0]) and len(parts[1]) == 40:
        key, secret = parts
raw = servers.RawS3('https://s3.us-east-2.amazonaws.com', 'us-east-2', key, secret, 'put.gd')
keys = raw.list_keys('acceptance/f2180-')
ups = raw.list_uploads('acceptance/f2180-')
print('objects under acceptance/f2180-:', len(keys), '| incomplete multipart uploads:', None if ups is None else len(ups))
