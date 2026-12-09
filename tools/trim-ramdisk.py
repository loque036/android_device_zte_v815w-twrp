#!/usr/bin/env python
"""Remove files from the built recovery root that this phone does not need, so the gzip ramdisk fits
the 6 MiB recovery partition next to the 3.4 MB stock kernel (budget ~2.83 MB).

  trim-ramdisk.py <out>/recovery/root

Every removal is listed with its reason; the script prints the bytes saved.
"""
import os, re, sys

root = sys.argv[1]
KEEP_LANGUAGES = {"en.xml"}

REMOVE = [
    # (path relative to root, reason)
    ("sbin/healthd", "battery level is read from sysfs by TWRP itself; MTK kernel charges on its own"),
    ("init.recovery.hlthchrg25.rc", "starts healthd (removed)"),
]


def rm(path, why, saved):
    full = os.path.join(root, path)
    if os.path.lexists(full):
        size = os.lstat(full).st_size
        os.remove(full)
        print("removed %-40s %8d  %s" % (path, size, why))
        return saved + size
    return saved


def main():
    saved = 0
    for path, why in REMOVE:
        saved = rm(path, why, saved)
    lang = os.path.join(root, "twres", "languages")
    if os.path.isdir(lang):
        for f in sorted(os.listdir(lang)):
            if f not in KEEP_LANGUAGES:
                saved = rm(os.path.join("twres", "languages", f), "only English is kept", saved)
    # drop imports of rc files that were removed
    for rc in ("init.rc", "init.recovery.service.rc"):
        p = os.path.join(root, rc)
        if not os.path.exists(p):
            continue
        s = open(p).read()
        t = re.sub(r"^import /init\.recovery\.hlthchrg25\.rc\n", "", s, flags=re.M)
        if t != s:
            open(p, "w").write(t)
            print("edited  %s: removed import of init.recovery.hlthchrg25.rc" % rc)
    print("saved %d bytes" % saved)


if __name__ == "__main__":
    main()
