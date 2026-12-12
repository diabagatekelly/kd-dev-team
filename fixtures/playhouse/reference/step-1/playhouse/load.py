"""The command that loads the office's files, run while the product is stopped."""

import sys

from playhouse import records

try:
    records.load(sys.argv[1], sys.argv[2])
except records.Refused as refused:
    sys.exit(str(refused))
