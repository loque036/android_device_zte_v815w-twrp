# Changelog

Every TWRP build that boots on the phone (ZTE Kis II Max V815W), newest first.

## 2026-12-09, build 7 (flashed to the recovery partition on 2026-12-09)

Image 6203392 bytes, 88064 bytes free in the 6 MiB recovery partition.

- CPU temperature shows: TWRP now reads `mtktscpu` (`/sys/class/thermal/thermal_zone4/temp`). Zone 0 on
  this phone is `mtktswmt` (the Wi-Fi/WMT sensor) and reads 0, so builds up to 6 showed 0 °C.
- `tools/build.sh` always rebuilds the recovery objects: the 5.1 make does not notice changed `TW_*` flags.

Tested on the phone: flashed with SP Flash Tool Write Memory at 0x2F80000, started with
`adb reboot recovery`; boots, CPU temperature is correct (about 34 °C). Then, all from the TWRP command line
(`twrp ...` over adb):
- Backup of boot, cache and data (162 MB in 22 s) to internal storage.
- Restore: a marker file written to /data after the backup is gone after restoring data; cache and data
  are formatted with make_ext4fs and refilled, SELinux labels come back; boot is byte-identical afterwards.
  Android boots normally on the restored /data; IMEI still valid, modem firmware loaded.
- Wipe cache (make_ext4fs).
- Installing a zip from internal storage and with `adb sideload` (a test zip with a shell update-binary
  that writes a marker to /cache).

Not tested yet: restoring a backup made on another build, installing real ROM zips (none exist yet),
wiping/formatting /data from the GUI.

Known limits: same as build 6 without the CPU temperature (no ext4 Repair/Resize, no MTP, no adb backup
to a PC, English only, clock wrong until set).

## 2026-12-09, build 6 (flashed to the recovery partition on 2026-12-09)

First release: TWRP 3.7.0_9 from the twrp-5.1 minimal manifest, stock 3.4.67 kernel.
Image 6203392 bytes, 88064 bytes free in the 6 MiB recovery partition.

- Fits the 6 MiB partition: the gzip ramdisk went from 5.35 MB (build 1) to 2.75 MB. See the README for
  everything that was removed and why.
- `tools/patch-twrp.py`: `nullptr` fix for the 5.1 build system; `md5` dropped from TWRP's toolbox so
  libcrypto (1 MB) can go.
- `tools/trim-ramdisk.py`, `tools/pack-recovery.py` (MTK headers, byte-identical self-test against the
  stock recovery).

Tested on the phone:
- `fastboot boot` does not work on this lk (it stays in fastboot, also with the stock recovery), and
  `fastboot flash recovery` is refused ("partition 'recovery' not support flash"). Flashed with SP Flash
  Tool **Write Memory** at 0x2F80000 (image padded to 6 MiB), read back byte-identical.
- Android still boots normally; `adb reboot recovery` starts TWRP.
- Display (480x800, correct colors), touch, vibration, brightness, battery level and charging,
  adb shell/push/pull.
- /data, /cache, internal storage (/emmc, vfat) mount; /system mounts and shows the stock build.
- MTK raw partitions (/dev/bootimg, /dev/recovery, /dev/uboot, /dev/logo, /dev/nvram) read at full size.
- Backup of boot + recovery: the boot backup is byte-identical to the SP Flash Tool dump (SHA-256 and
  TWRP's own MD5).

Not tested yet: restore, installing zips, adb sideload, wipe/format.

Known limits:
- CPU temperature shows 0 Â°C (reads the Wi-Fi sensor; fixed in the next build).
- No ext4 Repair/Resize, no MTP (use `adb push`/`adb pull`), no adb backup to a PC, English only.
- The clock is wrong until it is set (same as in Android).

## Unreleased: builds 1-5 (2026-12-09)

- Build 1 boots nowhere: 8.8 MB, too big for the partition, and `fastboot boot` does not work on this lk.
- Builds 2-5: shrinking the ramdisk (5.35 -> 3.84 -> 3.05 MB) and build fixes (toolbox tools.h, pigz).
