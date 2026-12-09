# TWRP for the ZTE Kis II Max (V815W)

Device tree for building [TWRP](https://twrp.me) for the **ZTE Kis II Max** (V815W, product P172R10,
MediaTek MT6572, 512 MB RAM) from the `twrp-5.1` minimal manifest, using the stock Android 4.4.2 kernel.

| | |
|---|---|
| Status | build 6 (2026-12-09) **flashed and booting** (release `twrp-5.1-20261209-build6`); build 7 (CPU temperature) built, not flashed yet |
| Branch | twrp-5.1 (Omni minimal manifest) |
| Kernel | stock ZTE B03 3.4.67 zImage (prebuilt) |
| Recovery partition | 6 MiB (6291456 bytes) |

## Constraints

- **Ramdisk budget ~2.8 MB, gzip only.** The stock kernel only has a gzip initramfs decompressor
  (lzma/xz/lzo are compiled out) and takes 3.4 MB of the 6 MiB recovery partition.
  `tools/pack-recovery.py` reports whether an image fits; images that don't fit can still be tested with
  `fastboot boot`.
- **MediaTek headers.** The kernel and ramdisk each need a 512-byte MTK header ("KERNEL" / "RECOVERY").
  `tools/pack-recovery.py` adds them; `--selftest` rebuilds the stock recovery byte-identically.
- **Old kernel.** Kernel 3.4 can't load Android 6.0+ sepolicy (version 30), hence the 5.1 tree.
- **dumchar layout.** No by-name links. Block devices: system `mmcblk0p4`, cache `p5`, data `p6`,
  internal storage (vfat) `p7`, protect_f/s `p2`/`p3`. Raw partitions use MTK's `/dev/bootimg`,
  `/dev/recovery`, `/dev/logo`, `/dev/nvram`, ...

## What was removed to fit

The ramdisk went from 5.35 MB to 2.75 MB (gzip):

| Removed | How |
|---|---|
| bash, nano (+ ncurses, libssh, libssl) | `TW_EXCLUDE_BASH`, `TW_EXCLUDE_NANO` |
| tzdata, encrypted backups, sgdisk, MTP | `TW_EXCLUDE_TZDATA`, `TW_EXCLUDE_ENCRYPTED_BACKUPS`, `BOARD_HAS_NO_REAL_SDCARD`, `TW_EXCLUDE_MTP` |
| libcrypto (1 MB) | `tools/patch-twrp.py` drops `md5` from TWRP's toolbox, its only user |
| non-English languages, healthd, DroidSansMono (-> Roboto) | `tools/trim-ramdisk.py` |
| e2fsprogs (e2fsck, mke2fs, resize2fs, tune2fs + libs) | `tools/trim-ramdisk.py`: ext4 is formatted by TWRP's built-in make_ext4fs; **no ext4 Repair/Resize** |
| adb backup (`bu`), TWRP app, fatlabel | `tools/trim-ramdisk.py` |

The ramdisk is compressed with `pigz -11` (zopfli). `trim-ramdisk.py` only drops a library when nothing
left in the ramdisk links it.

## Build

```
repo init --depth=1 -u https://github.com/minimal-manifest-twrp/platform_manifest_twrp_omni -b twrp-5.1
repo sync -c --no-tags
git clone <this repo> device/zte/v815w
bash device/zte/v815w/tools/build.sh    # Ubuntu 14.04 environment (OpenJDK 7, python 2.7)
```

Result: `out/target/product/v815w/twrp-v815w.img`.

## Test

`fastboot boot` does **not** work on this phone's lk: it accepts the image and stays in fastboot (also with
the stock recovery). `fastboot flash recovery` is refused too ("partition 'recovery' not support flash"). Flash with SP Flash
Tool: Advanced Mode (Ctrl+Alt+V), Window > Write Memory, region EMMC_USER, begin address **0x2F80000**,
file = the image padded with zeros to 6 MiB (6291456 bytes). Phone off, battery in, plug USB without
buttons. Then start Android and `adb reboot recovery`. Keep a copy of the stock recovery partition to go
back (same way).

Changes per build: [CHANGELOG.md](CHANGELOG.md).
