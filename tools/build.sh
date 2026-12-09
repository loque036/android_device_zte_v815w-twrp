#!/bin/bash
# Build TWRP for the ZTE Kis II Max (v815w) from the twrp-5.1 minimal manifest.
# Runs inside container kis2max-twrp-build (image rom-build:kis2max), tree at /src, device tree at
# /src/device/zte/v815w. Output: /src/out/target/product/v815w/twrp-v815w.img (MTK headers added).
set -e
step(){ echo "##### [$(date '+%Y-%m-%d %H:%M:%S')] $*"; }
cd /src
export USE_CCACHE=1 CCACHE_DIR=/ccache
step "patch twrp"
python device/zte/v815w/tools/patch-twrp.py
step "lunch omni_v815w-eng"
source build/envsetup.sh >/dev/null
lunch omni_v815w-eng
P="$OUT"
# stale files in recovery/root would end up in the ramdisk
rm -rf "$P/recovery/root" "$P/ramdisk-recovery.img"
# toolbox's generated tools.h does not notice the patched command list (patch-twrp.py): rebuild it
rm -rf "$P/obj/EXECUTABLES/toolbox_recovery_intermediates"
# BoardConfig TW_* flags become -D defines; the 5.1 make does not notice changed flags: rebuild recovery
rm -rf "$P/obj/EXECUTABLES/recovery_intermediates"
step "build recovery ramdisk"
make -j"${JOBS:-4}" recoveryimage
step "trim + repack ramdisk (pigz -11, zopfli gzip)"
python device/zte/v815w/tools/trim-ramdisk.py "$P/recovery/root"
out/host/linux-x86/bin/mkbootfs "$P/recovery/root" | pigz -11 -n > "$P/ramdisk-recovery-trimmed.img"
step "pack"
python device/zte/v815w/tools/pack-recovery.py device/zte/v815w/prebuilt/kernel "$P/ramdisk-recovery-trimmed.img" "$P/twrp-v815w.img"
sha256sum "$P/twrp-v815w.img"
step "DONE"
