#!/usr/bin/env python
"""Fixes applied to the twrp-5.1 tree before building (idempotent; run from the tree root).
Each patch: (file, old text, new text, why). Prints what it did; fails if a patch no longer applies."""
import sys

PATCHES = [
    ("bootable/recovery/partition.cpp",
     "if (sml != nullptr) {",
     "if (sml != NULL) {",
     "the recovery module is compiled without C++11 on the 5.1 build system: nullptr is undeclared"),
    ("system/core/toolbox/Android.mk",
     "    md5 \\\n    mkdir \\\n",
     "    mkdir \\\n",
     "size: md5 is the only toolbox command that needs libcrypto (1 MB, 527 KB gzipped)"),
    ("system/core/toolbox/Android.mk",
     "LOCAL_SHARED_LIBRARIES := \\\n    libcrypto \\\n    libcutils \\\n",
     "LOCAL_SHARED_LIBRARIES := \\\n    libcutils \\\n",
     "size: toolbox no longer needs libcrypto once md5 is gone"),
]


def main():
    bad = 0
    for path, old, new, why in PATCHES:
        s = open(path).read()
        if new in s and old not in s:
            print("already: %s (%s)" % (path, why))
        elif s.count(old) == 1:
            open(path, "w").write(s.replace(old, new))
            print("patched: %s (%s)" % (path, why))
        else:
            print("FAILED:  %s: expected text found %d times" % (path, s.count(old)))
            bad += 1
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
