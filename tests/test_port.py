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
        stats: dict = {}
        port.patch_device_features_xml(self.work, stats)
        out_xml = self.work / "product" / "etc" / "device_features" / "Infinix-X6833B.xml"
        self.assertTrue(out_xml.exists())
        root = ET.parse(out_xml).getroot()
        vals = {n.get("name"): n.text for n in root if n.tag in ("bool", "integer")}
        self.assertEqual(vals["support_aod"], "false")
        self.assertEqual(vals["fod_solution"], "0")
        self.assertEqual(vals["defaultFps"], "120")

        port.patch_props(self.work, stats, performance_build=True)
        prod_txt = (self.work / "product" / "etc" / "build.prop").read_text(encoding="utf-8")
        self.assertIn("ro.hwui.use_vulkan=true", prod_txt)
        self.assertIn("debug.hwui.renderer=skiavk", prod_txt)
        self.assertIn("debug.renderengine.blur_algorithm=kawase", prod_txt)
        self.assertIn("ro.debuggable=0", prod_txt)
        self.assertIn("ro.surface_flinger.has_wide_color_display=false", prod_txt)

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
