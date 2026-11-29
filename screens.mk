PRODUCT_SOONG_NAMESPACES += vendor/onyx/screens

PRODUCT_PACKAGES += \
    onyx_screens_charging \
    onyx_screens_poweroff \
    onyx_screens_sleep

TARGET_BOOTANIMATION := vendor/onyx/screens/prebuilt/bootanimation-onyx.zip

WITH_LINEAGE_CHARGER := false
$(call soong_config_set_bool,lineage_charger,vendor,false)
