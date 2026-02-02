---
description: Update the code dump file with all source code
---

1. Run the following command to concatenate all python files in `src` (recursively) into `tests/dump.txt`:
// turbo
```bash
find src main.py -name "*.py" | sort | while read f; do echo "--------------------------------------------------"; echo "File: $f"; echo "--------------------------------------------------"; cat "$f"; echo ""; echo ""; done > tests/dump.txt
```
