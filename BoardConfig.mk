# ZTE Kis II Max (V815W / P172R10), MediaTek MT6572, stock Android 4.4.2 kernel 3.4.67
LOCAL_PATH := device/zte/v815w

# Platform
TARGET_BOARD_PLATFORM := mt6572
TARGET_BOOTLOADER_BOARD_NAME := ztenj72_we_72_kk
TARGET_NO_BOOTLOADER := true
TARGET_ARCH := arm
TARGET_ARCH_VARIANT := armv7-a-neon
TARGET_CPU_ABI := armeabi-v7a
TARGET_CPU_ABI2 := armeabi
TARGET_CPU_VARIANT := cortex-a7
TARGET_CPU_SMP := true
ARCH_ARM_HAVE_TLS_REGISTER := true

# Kernel: stock ZTE B03 zImage (XZ), MTK 512-byte header stripped; tools/pack-recovery.py puts it back.
# Stock recovery image header: page 2048, base 0x10000000, ramdisk 0x11000000, tags 0x10000100, empty cmdline.
TARGET_PREBUILT_KERNEL := $(LOCAL_PATH)/prebuilt/kernel
BOARD_KERNEL_BASE := 0x10000000
BOARD_KERNEL_PAGESIZE := 2048
BOARD_KERNEL_CMDLINE :=
BOARD_MKBOOTIMG_ARGS := --ramdisk_offset 0x01000000 --tags_offset 0x00000100

# Partitions. The real recovery partition is 6291456 bytes; the build's own size check is relaxed so a
# too-big image can still be tested with `fastboot boot` - tools/pack-recovery.py reports whether it fits.
BOARD_BOOTIMAGE_PARTITION_SIZE := 6291456
BOARD_RECOVERYIMAGE_PARTITION_SIZE := 16777216
BOARD_SYSTEMIMAGE_PARTITION_SIZE := 891289600
BOARD_USERDATAIMAGE_PARTITION_SIZE := 1387266048
BOARD_CACHEIMAGE_PARTITION_SIZE := 235929600
BOARD_FLASH_BLOCK_SIZE := 131072
TARGET_USERIMAGES_USE_EXT4 := true
TARGET_RECOVERY_FSTAB := $(LOCAL_PATH)/recovery.fstab

# Display (240 dpi FWVGA, MTK framebuffer)
TW_THEME := portrait_mdpi
RECOVERY_GRAPHICS_USE_LINELENGTH := true
TARGET_RECOVERY_PIXEL_FORMAT := "RGBA_8888"
TW_BRIGHTNESS_PATH := /sys/class/leds/lcd-backlight/brightness
TW_MAX_BRIGHTNESS := 255
TW_CUSTOM_BATTERY_PATH := /sys/class/power_supply/battery
# thermal_zone0 is mtktswmt (WMT/Wi-Fi, reads 0); mtktscpu is zone 4
TW_CUSTOM_CPU_TEMP_PATH := /sys/class/thermal/thermal_zone4/temp

# Storage
TW_NO_USB_STORAGE := true
BOARD_SUPPRESS_SECURE_ERASE := true

# Size: the kernel only has a gzip initramfs decompressor and leaves ~2.8 MB of the 6 MiB partition
TW_EXCLUDE_SUPERSU := true
TW_NO_EXFAT := true
TW_NO_EXFAT_FUSE := true
TW_INCLUDE_CRYPTO := false
TW_USE_TOOLBOX := true
TW_EXCLUDE_NANO := true
TW_EXCLUDE_BASH := true
TW_EXCLUDE_TZDATA := true
TW_EXCLUDE_ENCRYPTED_BACKUPS := true
# no sgdisk: SD card partitioning is not needed
BOARD_HAS_NO_REAL_SDCARD := true
# no MTP: use adb push/pull
TW_EXCLUDE_MTP := true
