# HyperOS 3 Global (Android 16) for Infinix Note 30 (`X6833B`)

[![Download Single ZIP](https://img.shields.io/badge/Download-Single%20ZIP%20(4.74%20GiB)-FF6600?style=for-the-badge&logo=sourceforge&logoColor=white)](https://sourceforge.net/projects/infinix-x6833b-roms/files/HyperOS3-Global/HyperOS3-Global-OS3.0.308.0.WNFMIXM-X6833B-Port-r3.zip/download)
[![Latest Release](https://img.shields.io/github/v/release/Rimsovannara/hyperos3_global_port_infinix_X6833B?style=for-the-badge&label=Latest&color=2ea44f)](https://github.com/Rimsovannara/hyperos3_global_port_infinix_X6833B/releases/latest)
[![Android 16](https://img.shields.io/badge/Android-16-3DDC84?style=for-the-badge&logo=android&logoColor=white)](#what-works-live-verified-on-x6833b)
[![No Root](https://img.shields.io/badge/Root-Not%20Included-blue?style=for-the-badge)](#safety-guarantees)

Clean, **live-verified HyperOS 3 Global (`OS3.0.308.0.WNFMIXM` / Android 16)** recovery-flashable ROM for the **Infinix Note 30 (`X6833B`, MediaTek Helio G99 `MT6789`)**, ported from **Redmi Note 13 Pro 4G / POCO M6 Pro (`emerald_global`)** — an **exact `MT6789` Helio G99 SoC + Mali-G57 MC2** sibling!

---

## Easy 1-Click Download (`r3` — Latest)

> **New to flashing?** Click the single-file SourceForge link below — **you do NOT need to download or merge `.zip.000 / .001 / .002` files!**

- **Direct Single Flashable ZIP (Recommended):**
  [**HyperOS3-Global-OS3.0.308.0.WNFMIXM-X6833B-Port-r3.zip** (`4.74 GiB`)](https://sourceforge.net/projects/infinix-x6833b-roms/files/HyperOS3-Global/HyperOS3-Global-OS3.0.308.0.WNFMIXM-X6833B-Port-r3.zip/download)
- **GitHub Release & SHA-256:** [`experimental-r3`](https://github.com/Rimsovannara/hyperos3_global_port_infinix_X6833B/releases/latest)
- **SHA-256:** `4f8293bc7e080ef3585a47c74122f35fd0cb274d5e0bd61a23fc79fff346aa2f`

---

## Beginner Step-by-Step Install Guide

### What You Need First
- **Infinix Note 30 (`X6833B`)** with an unlocked bootloader and stock **Android 14 (`240703V808`)** base.
- A custom recovery installed: [OrangeFox R12.0 A14](https://github.com/Rimsovannara/ofox_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [TWRP A14](https://github.com/Rimsovannara/recovery_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [PBRP A14](https://github.com/Rimsovannara/pbrp_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [SHRP A14](https://github.com/Rimsovannara/shrp_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [Lineage Recovery A14](https://github.com/Rimsovannara/lineage_recovery_infinix_X6833B/releases/tag/v2.0-A14-240703V808)
- Back up your personal files before starting.

### 4 Simple Steps
1. **Download** [`HyperOS3-Global-OS3.0.308.0.WNFMIXM-X6833B-Port-r3.zip`](https://sourceforge.net/projects/infinix-x6833b-roms/files/HyperOS3-Global/HyperOS3-Global-OS3.0.308.0.WNFMIXM-X6833B-Port-r3.zip/download) to your phone or SD card.
2. **Boot into Recovery** (OrangeFox / TWRP / PBRP / SHRP) and **Install / Flash** the ZIP directly.
3. **First Install / Coming from another ROM:** Tap **Wipe → Format Data** → type `yes` and confirm.
4. Tap **Reboot → System** and wait ~2.5 minutes for first boot (`141 s` measured on `X6833B`).

---

## What Works (Live-Verified on `X6833B`)

- **Boot & Stability:** `141.0 s` clean first boot, **`0` crashes / `0` ANRs**.
- **Full Global Experience:** Built-in **Google Play Store / GMS** and all global languages out of the box (no China-ROM setup required).
- **Display & Performance:** `1080×2460 @ 120 / 90 / 60 Hz`, `460 DPI`, 12-bit (`0–4095`) IPS LCD backlight & auto-brightness, Mali-G57 Skia Vulkan HWUI (`skiavk`), single-pass Kawase blur, Helio G99 Champion 120 Hz tuning.
- **Hardware:** Dual-SIM 4G LTE RIL/Modem, Wi-Fi, Bluetooth, Cameras, Audio, Side Fingerprint, and USB MTP/ADB.

---

## Safety Guarantees

- Does **not** include root (preserves any existing KernelSU-Next / Magisk on `boot`).
- **ONLY** modifies `system`, `product`, and `system_ext` on the active slot — **never touches** `vendor`, `vendor_dlkm`, `odm_dlkm`, `boot`, `vendor_boot`, `proinfo`, or `nvram`.
- Automatically backs up `vbmeta` to `/sdcard/Download/` before disabling AVB flags.
---

## All Infinix Note 30 (`X6833B`) ROMs & Recoveries Hub

Looking for another ROM for **Infinix Note 30 (`X6833B`)**? All single flashable ZIPs are hosted on [SourceForge (`infinix-x6833b-roms`)](https://sourceforge.net/projects/infinix-x6833b-roms/files/):

| ROM | Android | Latest | Status on `X6833B` | Direct Download |
| :--- | :---: | :---: | :--- | :--- |
| [**OxygenOS 15 Global**](https://github.com/Rimsovannara/oxygenos15_port_infinix_X6833B) | 15 | `r10` | Live-verified (`57s` boot, full HW, instant Power key & LCD) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/OxygenOS-15/OxygenOS15-CPH2605_15.0.0.2000_EX01-X6833B-Port-r10.zip/download) |
| [**HyperOS 4 China**](https://github.com/Rimsovannara/hyperos4_port_infinix_X6833B) | 17 | `r8` | Live-verified (locked `120 Hz`, Liquid Glass, full HW) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/HyperOS4-China/HyperOS4-OS4.0.4.0.XOJCNXM-X6833B-Experimental-Port-r8.zip/download) |
| [**HyperOS 3 Global**](https://github.com/Rimsovannara/hyperos3_global_port_infinix_X6833B) | 16 | `r3` | Live-verified (`141s` boot, Global GMS, full HW) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/HyperOS3-Global/HyperOS3-Global-OS3.0.308.0.WNFMIXM-X6833B-Port-r3.zip/download) |
| [**Evolution X 12.4 GAPPS**](https://github.com/Rimsovannara/aosp17_roms_infinix_X6833B) | 17 | `r3` | Live-verified (`77s` boot, full HW, `0` crashes) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/AOSP-Android17/EvolutionX-12.4-GAPPS-A17-12.4-20261201-X6833B-r3.zip/download) |
| [**crDroid 13.1 GAPPS**](https://github.com/Rimsovannara/aosp17_roms_infinix_X6833B) | 17 | `r3` | Live-verified (`56s` boot, full HW, `0` crashes) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/AOSP-Android17/crDroid-13.1-GAPPS-A17-13.1-20261202-X6833B-r3.zip/download) |
| [**Nothing OS 5.0 Global**](https://github.com/Rimsovannara/nothingos5_port_infinix_X6833B) | 17 | `r6` | Beta (`153s` boot, Wi-Fi/BT/Cam/FP OK; **no SIM RIL**) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/NothingOS-5.0/NothingOS5-C5.0-261112-1938-X6833B-Port-r6.zip/download) |
| [**Pyongyang 2407 Modernized**](https://github.com/Rimsovannara/pyongyang2407_port_infinix_X6833B) | 17 | `r2` | Live-verified (`51s` boot, crDroid 13.1 + 2407 media pack) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/Pyongyang-2407/Pyongyang2407-Modernized-A17-X6833B-r2.zip/download) |

**Compatible Android 14 Recoveries:** [OrangeFox R12.0 A14](https://github.com/Rimsovannara/ofox_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [TWRP A14](https://github.com/Rimsovannara/recovery_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [PBRP A14](https://github.com/Rimsovannara/pbrp_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [SHRP A14](https://github.com/Rimsovannara/shrp_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [Lineage Recovery A14](https://github.com/Rimsovannara/lineage_recovery_infinix_X6833B/releases/tag/v2.0-A14-240703V808)
