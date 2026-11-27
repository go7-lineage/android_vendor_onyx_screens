# android_vendor_onyx_screens

Sleep, power-off and boot animation images for the Boox Go 7 on LineageOS

`prebuilt/` is the unmodified output of `nix build && mkdir -p prebuilt && install -m 644 result/* prebuilt/`. It is committed so that building Android wouldn't need Nix.

`nix flake check` fails if `prebuilt/` differs from a fresh build.

## Using in a device tree

1. Check it out next to the device, such as in a local manifest:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<manifest>
    <project name="go7-lineage/android_vendor_onyx_screens" path="vendor/onyx/screens" remote="github" revision="master" />
    ...
</manifest>
```

2. In `device.mk`, `$(call inherit-product, vendor/onyx/screens/screens.mk)`
