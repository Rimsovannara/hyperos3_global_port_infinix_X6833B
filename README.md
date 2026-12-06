# HyperOS 3 Global Port for Infinix Note 30 (`X6833B`)

Automated GitHub Actions porting pipeline that builds a clean **HyperOS 3 Global (`OS3.0.308.0.WNFMIXM` / Android 16)** recovery-flashable dynamic-partition ROM for the **Infinix Note 30 (`X6833B`, MediaTek Helio G99 `MT6789`)**, ported from an **exact 1:1 Helio G99 donor** (`emerald_global` — Redmi Note 13 Pro 4G / POCO M6 Pro).

> **1-Click Single Flashable ZIP (SourceForge Global Mirrors):**
> [Download from SourceForge (`HyperOS3-Global/`)](https://sourceforge.net/projects/hyperos4-infinix-x6833b/files/HyperOS3-Global/)

> **Status:** Automated CI build with full EROFS permission, SELinux context, SHA-256, and super partition budget verification. Hardware testing on `X6833B` is recommended after backing up your data. Does **not** include root (preserves any existing KernelSU-Next / Magisk on `boot`).

---

## Target vs. Donor Hardware Match

| Property | Target (`Infinix-X6833B`) | Donor (`emerald_global`) |
| --- | --- | --- |
| **OS / Android** | Stock Android 14 / Android 12 Vendor (`VNDK 31`) | **HyperOS 3 Global (`OS3.0.308.0.WNFMIXM`, Android 16)** |
| **SoC / CPU** | **MediaTek Helio G99 (`MT6789`)** — `2×A76 + 6×A55` | **MediaTek Helio G99 (`MT6789`)** — Exact 1:1 match |
| **GPU** | **Mali-G57 MC2** (Vulkan 1.1) | **Mali-G57 MC2** (Exact 1:1 match) |
| **Display** | `1080×2460` 120/90/60 Hz 8-bit IPS LCD (`460` DPI) | Adjusted via `Infinix-X6833B.xml` + 12-bit LCD RROs |
| **Google Services** | Full Global GMS / Play Store / Gboard / All Languages | Native Global OTA |

---

## Key Features & Helio G99 Optimizations

- **True Global HyperOS 3**: Native Google Play Store & GMS, Global Setup Wizard, all languages (including Khmer & English), Global Themes, and zero Xiaomi ad/MSA/sponsor bloat.
- **Champion 120 Hz Helio G99 Stack**:
  - Native **Skia Vulkan HWUI** (`ro.hwui.use_vulkan=true`, `debug.hwui.renderer=skiavk`) + `SkiaGL` RenderEngine with single-pass **`Kawase` blur**.
  - Tuned 120 Hz SurfaceFlinger (`2 ms` HWC min, `11.1 / 13.8–16.6 ms` durations, `acquired_buffers=4`, `has_wide_color_display=false`, `vendor.debug.sf.cpupolicy=0`).
  - **Mali-G57 MC2 GED fast GPU DVFS** + **MediaTek FPSGO 120 Hz rescue** (`thrm_temp_th=75°C`).
  - **6 ms CFS preemption**, EAS `uclamp` (`display=35%`, `foreground=15%`, `rt=360`), BIG-core animator pinning (`6-7`), lockless **UFS `none`** scheduler, USAP Zygote pool, and LITTLE-core `dex2oat` isolation.
- **X6833B Hardware Compatibility**:
  - Static RRO overlays (`X6833BFrameworkResOverlay.apk` + `MiuiFrameworkResOverlay.apk`) for 12-bit IPS LCD backlight scaling and exact auto-brightness curve.
  - `Infinix-X6833B.xml` device features (`120/90/60 Hz`, AOD/FOD/IR disabled).
  - Linux `5.10` BPF/apexd/iorapd init shims, `VNDK 31` VINTF registration, and HWC 2.3 `libsurfaceflinger.so` binary patch.

---

## Flashing Instructions

1. Download the single `.zip` from [SourceForge (`HyperOS3-Global/`)](https://sourceforge.net/projects/hyperos4-infinix-x6833b/files/HyperOS3-Global/) (or GitHub Releases).
2. Boot into **OrangeFox, TWRP, PBRP, or SHRP** recovery.
3. Flash the ZIP directly.
4. **First install / coming from another ROM:** go to **Wipe → Format Data** → type `yes`.
5. Tap **Reboot → System**.

### Safety Guarantees

- **ONLY** resizes and flashes `system`, `product`, and `system_ext` on the active slot.
- **NEVER** modifies `vendor`, `vendor_dlkm`, `odm_dlkm`, `boot` (root preserved), `vendor_boot` (recovery preserved), `proinfo`, or `nvram`.
- Automatically backs up `vbmeta` to `/sdcard/Download/vbmeta<slot>_backup_before_hyperos3.img` before disabling AVB flags.
