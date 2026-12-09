#!/usr/bin/env python
"""Pack a recovery image for the ZTE Kis II Max (MT6572) the way the stock one is built:
Android boot image v0, page 2048, base 0x10000000, and a 512-byte MediaTek header in front of the
kernel ("KERNEL") and the ramdisk ("RECOVERY").

  pack-recovery.py <zImage> <ramdisk.cpio.gz> <out.img>
  pack-recovery.py --selftest <stock RECOVERY.img>   (unpack + repack must be byte-identical)

Works with python 2.7 (Ubuntu 14.04 build image) and python 3.
"""
import hashlib, struct, sys

PAGE = 2048
BASE = 0x10000000
KERNEL_OFF, RAMDISK_OFF, SECOND_OFF, TAGS_OFF = 0x8000, 0x1000000, 0xF00000, 0x100
PARTITION = 6291456          # real recovery partition size
MTK_MAGIC = 0x58881688


def mtk_header(data, name):
    """data with its 512-byte MediaTek header in front"""
    h = struct.pack("<II32s", MTK_MAGIC, len(data), name.encode("ascii"))
    return h + b"\xff" * (512 - len(h)) + data


def pad(b):
    return b + b"\0" * ((PAGE - len(b) % PAGE) % PAGE)


def bootimg(kernel, ramdisk):
    sha = hashlib.sha1()
    for blob in (kernel, ramdisk, b""):
        sha.update(blob)
        sha.update(struct.pack("<I", len(blob)))
    hdr = b"ANDROID!" + struct.pack("<10I", len(kernel), BASE + KERNEL_OFF, len(ramdisk), BASE + RAMDISK_OFF,
                                    0, BASE + SECOND_OFF, BASE + TAGS_OFF, PAGE, 0, 0)
    hdr += b"\0" * 16 + b"\0" * 512 + sha.digest() + b"\0" * 12
    return pad(hdr) + pad(kernel) + pad(ramdisk)


def unpack(img):
    ks, ka, rs = struct.unpack("<3I", img[8:20])
    k = img[PAGE:PAGE + ks]
    r0 = PAGE + (ks + PAGE - 1) // PAGE * PAGE
    return k, img[r0:r0 + rs]


def main():
    if sys.argv[1] == "--selftest":
        stock = open(sys.argv[2], "rb").read()
        k, r = unpack(stock)
        assert struct.unpack("<I", k[:4])[0] == MTK_MAGIC and struct.unpack("<I", r[:4])[0] == MTK_MAGIC
        name_k = k[8:40].rstrip(b"\0").decode()
        name_r = r[8:40].rstrip(b"\0").decode()
        again = bootimg(mtk_header(k[512:], name_k), mtk_header(r[512:], name_r))
        same = stock[:len(again)] == again and stock[len(again):].strip(b"\0") == b""
        print("selftest:", "byte-identical" if same else "DIFFERENT", len(again), "bytes used")
        sys.exit(0 if same else 1)
    zimage = open(sys.argv[1], "rb").read()
    ramdisk = open(sys.argv[2], "rb").read()
    assert ramdisk[:2] == b"\x1f\x8b", "ramdisk must be gzip: this kernel has no other initramfs decompressor"
    img = bootimg(mtk_header(zimage, "KERNEL"), mtk_header(ramdisk, "RECOVERY"))
    open(sys.argv[3], "wb").write(img)
    free = PARTITION - len(img)
    print("recovery image %d bytes (kernel %d, ramdisk %d): %s" % (
        len(img), len(zimage), len(ramdisk),
        "fits the 6 MiB partition, %d bytes free" % free if free >= 0 else
        "TOO BIG for the partition by %d bytes (fastboot boot only)" % -free))


if __name__ == "__main__":
    main()
