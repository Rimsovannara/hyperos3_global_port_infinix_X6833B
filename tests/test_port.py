import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
import sys

REPO_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_DIR / "scripts"))
import port_hyperos3_global as port


class HyperOS3GlobalPortTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.work = Path(self.tmp.name)
        (self.work / "system" / "system" / "etc" / "init").mkdir(parents=True)
        (self.work / "product" / "etc" / "device_features").mkdir(parents=True)
        (self.work / "system_ext" / "etc" / "vintf").mkdir(parents=True)
        (self.work / "config").mkdir(parents=True)
        (self.work / "system" / "system" / "build.prop").write_text("ro.miui.cust_erofs=1\n", encoding="utf-8")
        (self.work / "product" / "etc" / "build.prop").write_text("ro.miui.has_cust_partition=true\n", encoding="utf-8")
        (self.work / "system_ext" / "etc" / "build.prop").write_text("ro.product.system_ext.device=emerald\n", encoding="utf-8")
        (self.work / "product" / "etc" / "device_features" / "emerald.xml").write_text(
            '<?xml version="1.0" encoding="utf-8"?><features><bool name="support_aod">true</bool>'
            '<integer name="fod_solution">2</integer><integer-array name="fpsList"><item>60</item></integer-array></features>\n',
            encoding="utf-8",
        )
        (self.work / "system_ext" / "etc" / "vintf" / "manifest.xml").write_text(
            "<manifest version=\"1.0\" type=\"framework\">\n</manifest>\n", encoding="utf-8"
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_device_features_and_props(self) -> None:
        (self.work / "donor_vendor_features").mkdir(parents=True)
        (self.work / "donor_vendor_features" / "emerald.xml").write_text(
            '<?xml version="1.0" encoding="utf-8"?><features>'
            '<bool name="support_aod">true</bool>'
            '<bool name="support_displayfeature_hidl">true</bool>'
            '<integer name="screen_effect_supported">7</integer>'
            '<bool name="support_screen_paper_mode">true</bool>'
            '<integer name="fod_solution">2</integer>'
            '<integer-array name="fpsList"><item>60</item></integer-array>'
            '</features>\n',
            encoding="utf-8",
        )
        stats: dict = {}
        port.patch_device_features_xml(self.work, stats)
        out_xml = self.work / "product" / "etc" / "device_features" / "Infinix-X6833B.xml"
        self.assertTrue(out_xml.exists())
        root = ET.parse(out_xml).getroot()
        vals = {n.get("name"): n.text for n in root if n.tag in ("bool", "integer")}
        self.assertEqual(vals["support_aod"], "false")
        self.assertEqual(vals["fod_solution"], "0")
        self.assertEqual(vals["defaultFps"], "120")
        self.assertEqual(vals["screen_effect_supported"], "1")
        self.assertEqual(vals["support_displayfeature_hidl"], "false")
        self.assertEqual(vals["is_mediatek"], "true")
        self.assertEqual(vals["support_screen_paper_mode"], "true")
        self.assertTrue(stats["device_features_vendor_base"])

        port.patch_props(self.work, stats, performance_build=True)
        prod_txt = (self.work / "product" / "etc" / "build.prop").read_text(encoding="utf-8")
        self.assertIn("ro.hwui.use_vulkan=true", prod_txt)
        self.assertIn("debug.hwui.renderer=skiavk", prod_txt)
        self.assertIn("debug.renderengine.blur_algorithm=kawase", prod_txt)
        self.assertIn("ro.debuggable=0", prod_txt)
        self.assertIn("ro.surface_flinger.has_wide_color_display=false", prod_txt)

    def test_mi_ext_none_selinux_rejected_and_labeled(self) -> None:
        (self.work / "product" / "priv-app" / "GoogleDialer_arm64").mkdir(parents=True)
        (self.work / "product" / "priv-app" / "GoogleDialer_arm64" / "GoogleDialer_arm64.apk").write_bytes(b"apk")
        (self.work / "product" / "lib64").mkdir(parents=True)
        (self.work / "product" / "lib64" / "libfoo.so").write_bytes(b"elf")
        (self.work / "config" / "product_fs_config").write_text(
            "/ 0 0 0755\netc 0 0 0755\netc/build.prop 0 0 0644\n", encoding="utf-8"
        )
        (self.work / "config" / "product_file_contexts").write_text(
            "/ u:object_r:system_file:s0\n/etc u:object_r:system_file:s0\n/etc/build\\.prop u:object_r:system_file:s0\n"
            "/bad_entry <<none>>\n",
            encoding="utf-8",
        )
        (self.work / "config" / "mi_ext_fs_config").write_text(
            "mi_ext/product/priv-app/GoogleDialer_arm64 0 0 0755\n"
            "mi_ext/product/priv-app/GoogleDialer_arm64/GoogleDialer_arm64.apk 0 0 0644\n",
            encoding="utf-8",
        )
        (self.work / "config" / "mi_ext_file_contexts").write_text(
            "/mi_ext/product/priv-app/GoogleDialer_arm64 <<none>>\n"
            "/mi_ext/product/priv-app/GoogleDialer_arm64/GoogleDialer_arm64\\.apk u:object_r:unlabeled:s0\n",
            encoding="utf-8",
        )
        extra_fs, extra_fc = port.load_extra_metadata(self.work, ("mi_ext",))
        self.assertEqual(extra_fc, {})
        _, fc_cfg = port.sync_erofs_configs(self.work, "product", extra_fs, extra_fc)
        fc_txt = fc_cfg.read_text(encoding="utf-8")
        self.assertNotIn("<<none>>", fc_txt)
        self.assertNotIn("u:object_r:unlabeled", fc_txt)
        self.assertNotIn("\\-", fc_txt)
        self.assertIn("/bad_entry u:object_r:system_file:s0", fc_txt)
        self.assertIn("/priv-app/GoogleDialer_arm64 u:object_r:system_file:s0", fc_txt)
        self.assertIn("/priv-app/GoogleDialer_arm64/GoogleDialer_arm64\\.apk u:object_r:system_file:s0", fc_txt)
        self.assertIn("/lib64/libfoo\\.so u:object_r:system_lib_file:s0", fc_txt)

    def test_vintf_and_init_rc(self) -> None:
        stats: dict = {}
        (self.work / "system" / "system" / "etc" / "init" / "bpfloader.rc").write_text(
            "service bpfloader /system/bin/bpfloader\n    critical\n    reboot_on_failure reboot\n    wait_for_prop bpf.progs_loaded 1\n",
            encoding="utf-8",
        )
        port.patch_vintf_vndk31(self.work, stats)
        port.patch_kernel510_init_shims(self.work, REPO_DIR, stats)
        self.assertIn("<version>31</version>", (self.work / "system_ext" / "etc" / "vintf" / "manifest.xml").read_text())
        self.assertTrue((self.work / "system" / "system" / "etc" / "init" / "init.x6833b_hyperos3.rc").exists())
        bpf_txt = (self.work / "system" / "system" / "etc" / "init" / "bpfloader.rc").read_text()
        self.assertIn("setprop bpf.progs_loaded 1", bpf_txt)

    def test_rc_syntax_has_no_crlf_or_bad_tuning(self) -> None:
        rc = (REPO_DIR / "patches" / "init.x6833b_hyperos3.rc").read_bytes()
        self.assertNotIn(b"\r\n", rc)
        txt = rc.decode("utf-8")
        self.assertIn("write /sys/block/sda/queue/scheduler none", txt)
        self.assertIn("write /dev/cpuctl/display/cpu.uclamp.min 35", txt)
        self.assertNotIn("latch_unsignaled 1", txt)


if __name__ == "__main__":
    unittest.main()
