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
    # e2fsprogs: TWRP formats ext4 with its built-in make_ext4fs code and only calls these if present
    # (loses ext4 'Repair'/'Resize' in the GUI)
    ("sbin/e2fsck", "ext4 repair only (optional in TWRP)"),
    ("sbin/resize2fs", "ext4 resize only (optional in TWRP)"),
    ("sbin/tune2fs", "optional"),
    ("sbin/mke2fs", "ext4 is formatted with make_ext4fs code inside recovery"),
    ("sbin/bu", "adb backup to a PC (TWRP backups to storage still work)"),
    ("sbin/me.twrp.twrpapp.apk", "TWRP app installer, not needed"),
    ("sbin/fatlabel", "FAT label tool, not needed"),
]

# shared libraries removed only when nothing left in the ramdisk names them (checked in order, repeated)
DROP_IF_UNUSED = [
    "libcrypto.so", "libtwadbbu.so", "libext2fs.so", "libext2_quota.so", "libext2_e2p.so",
    "libext2_profile.so", "libext2_blkid.so", "libext2_uuid.so", "libext2_com_err.so", "libext2_misc.so",
]


def rm(path, why, saved):
    full = os.path.join(root, path)
    if os.path.lexists(full):
        size = os.lstat(full).st_size
        os.remove(full)
        print("removed %-40s %8d  %s" % (path, size, why))
        return saved + size
    return saved


def needed_by_others(lib):
    """True if any other file in the root still names lib (DT_NEEDED strings are plain text)"""
    name = lib.encode()
    for d, _, files in os.walk(root):
        for f in files:
            p = os.path.join(d, f)
            if os.path.islink(p) or f == lib:
                continue
            with open(p, "rb") as fh:
                if name in fh.read():
                    return p
    return None


def main():
    saved = 0
    for path, why in REMOVE:
        saved = rm(path, why, saved)
    changed = True
    while changed:
        changed = False
        for lib in DROP_IF_UNUSED:
            if not os.path.lexists(os.path.join(root, "sbin", lib)):
                continue
            user = needed_by_others(lib)
            if user is None:
                saved = rm("sbin/" + lib, "nothing links it any more", saved)
                changed = True
    for lib in DROP_IF_UNUSED:
        if os.path.lexists(os.path.join(root, "sbin", lib)):
            print("kept    sbin/%s: still needed by %s" % (lib, os.path.relpath(needed_by_others(lib), root)))
    mono = os.path.join(root, "twres", "fonts", "DroidSansMono.ttf")
    if os.path.isfile(mono) and not os.path.islink(mono):
        saved = rm("twres/fonts/DroidSansMono.ttf", "console font: use the theme's Roboto instead", saved)
        os.symlink("RobotoCondensed-Regular.ttf", mono)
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
