"""Check the generator's command-line output location and image contract."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from PIL import Image, ImageChops


SCRIPT = Path(__file__).resolve().with_name("generate_org_assets.py")
EXPECTED = {
    "avatar.png": (512, 512),
    "avatar-spectrum.png": (512, 512),
    "avatar-triad.png": (512, 512),
    "avatar-cyber.png": (512, 512),
    "banner.png": (1280, 360),
}


class AssetGenerationTests(unittest.TestCase):
    def test_default_and_explicit_output_from_unrelated_directory(self):
        with tempfile.TemporaryDirectory() as root:
            root = Path(root)
            checkout = root / "temporary checkout"
            tools = checkout / "tools"
            tools.mkdir(parents=True)
            script = tools / SCRIPT.name
            shutil.copyfile(SCRIPT, script)
            cwd = root / "unrelated directory"
            cwd.mkdir()

            subprocess.run([sys.executable, str(script)], cwd=cwd, check=True)
            default = checkout / "profile"
            self.assert_assets(default)
            self.assertEqual([], list(cwd.iterdir()))

            alternate = cwd / "preview" / "assets"
            subprocess.run(
                [sys.executable, str(script), "--output-dir", "preview/assets"],
                cwd=cwd,
                check=True,
            )
            self.assert_assets(alternate)
            for name in EXPECTED:
                with Image.open(default / name) as first, Image.open(alternate / name) as second:
                    self.assertEqual(first.mode, second.mode)
                    self.assertIsNone(ImageChops.difference(first, second).getbbox())

    def assert_assets(self, directory):
        self.assertEqual(set(EXPECTED), {path.name for path in directory.iterdir()})
        for name, size in EXPECTED.items():
            with Image.open(directory / name) as image:
                self.assertEqual("PNG", image.format)
                self.assertEqual(size, image.size)


if __name__ == "__main__":
    unittest.main()
