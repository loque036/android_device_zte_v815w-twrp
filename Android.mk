LOCAL_PATH := $(call my-dir)

ifeq ($(TARGET_DEVICE),v815w)
include $(call all-makefiles-under,$(LOCAL_PATH))
endif
