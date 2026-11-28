PRODUCT_SOONG_NAMESPACES += vendor/onyx/screens

PRODUCT_PACKAGES += \
    onyx_screens_bootanimation \
    onyx_screens_charging \
    onyx_screens_poweroff \
    onyx_screens_sleep

PRODUCT_PRODUCT_PROPERTIES += \
    ro.product.bootanim.file=bootanimation-onyx.zip

WITH_LINEAGE_CHARGER := false
$(call soong_config_set_bool,lineage_charger,vendor,false)
