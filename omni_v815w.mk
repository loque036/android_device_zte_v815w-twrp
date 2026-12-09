# TWRP for the ZTE Kis II Max (V815W / P172R10, MT6572), twrp-5.1 minimal manifest
$(call inherit-product, $(SRC_TARGET_DIR)/product/full_base.mk)
$(call inherit-product, vendor/omni/config/common.mk)

PRODUCT_COPY_FILES += device/zte/v815w/prebuilt/kernel:kernel

PRODUCT_DEVICE := v815w
PRODUCT_NAME := omni_v815w
PRODUCT_BRAND := ZTE
PRODUCT_MODEL := ZTE Kis II Max
PRODUCT_MANUFACTURER := ZTE
