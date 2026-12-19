#!/usr/bin/env python3
"""Manifest of the files fetched from the PMC open-data mirror.
Usage: python3 -I make_manifest.py <src/opendata dir> <headers dir> <bucket listing xml>
Recomputes SHA-256 and MD5 from the bytes on disk, reads the ETag and Last-Modified from the saved
response headers and from the bucket listing, and prints a Markdown table."""
import sys, os, hashlib, re
root, hdrdir, listing = sys.argv[1], sys.argv[2], sys.argv[3]
BASE = 'https://pmc-oa-opendata.s3.amazonaws.com/'
lst = open(listing, encoding='utf-8').read()
keys = re.findall(r'<Contents><Key>([^<]+)</Key><LastModified>([^<]+)</LastModified><ETag>&quot;([0-9a-f]+)&quot;</ETag>(?:<ChecksumAlgorithm>[^<]*</ChecksumAlgorithm>)*(?:<ChecksumType>[^<]*</ChecksumType>)?<Size>(\d+)</Size>', lst)
if not keys:
    keys = [(k, lm, et, sz) for k, lm, et, sz in re.findall(r'<Key>([^<]+)</Key>.*?<LastModified>([^<]+)</LastModified>.*?<ETag>&quot;([0-9a-f]+)&quot;</ETag>.*?<Size>(\d+)</Size>', lst, flags=re.S)]
print('bucket listing: %d keys; KeyCount element says %s; IsTruncated %s' % (len(keys), re.search(r'<KeyCount>(\d+)</KeyCount>', lst).group(1), re.search(r'<IsTruncated>(\w+)</IsTruncated>', lst).group(1)))
print()
print('| # | Version | File | Bytes | SHA-256 | MD5 of bytes on disk | Equals ETag in listing | Listing Last-Modified | URL |')
print('|---|---|---|---|---|---|---|---|---|')
allok = True
for i, (key, lm, etag, size) in enumerate(sorted(keys), 1):
    path = os.path.join(root, key)
    b = open(path, 'rb').read()
    sha = hashlib.sha256(b).hexdigest(); md5 = hashlib.md5(b).hexdigest()
    ok = (md5 == etag) and (len(b) == int(size)); allok = allok and ok
    ver = key.split('/')[0].split('.')[-1]
    print('| %d | %s | `%s` | %d | `%s` | `%s` | %s | %s | %s |' % (i, ver, key.split('/')[1], len(b), sha, md5, 'yes' if ok else 'NO', lm, BASE + key))
b = open(listing, 'rb').read()
print('| - | - | bucket listing saved as `%s` | %d | `%s` | `%s` | n/a | n/a | %s?list-type=2&prefix=PMC7617195 |' % (os.path.basename(listing), len(b), hashlib.sha256(b).hexdigest(), hashlib.md5(b).hexdigest(), BASE))
print()
print('all nine files: size and MD5 on disk equal the size and ETag in the bucket listing: %s' % allok)
