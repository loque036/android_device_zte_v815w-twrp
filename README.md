# TWRP for the ZTE Kis II Max (V815W)

Device tree for building [TWRP](https://twrp.me) for the **ZTE Kis II Max** (V815W, product P172R10,
MediaTek MT6572, 512 MB RAM) from the `twrp-5.1` minimal manifest, using the stock Android 4.4.2 kernel.

| | |
|---|---|
| Status | not built yet |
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

## Build

```
repo init --depth=1 -u https://github.com/minimal-manifest-twrp/platform_manifest_twrp_omni -b twrp-5.1
repo sync -c --no-tags
git clone <this repo> device/zte/v815w
bash device/zte/v815w/tools/build.sh    # Ubuntu 14.04 environment (OpenJDK 7, python 2.7)
```

Result: `out/target/product/v815w/twrp-v815w.img`.

## Test

```
adb reboot bootloader
fastboot boot twrp-v815w.img
```
