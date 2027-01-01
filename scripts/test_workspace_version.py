"""Metadata regression tests for version bumps and RC builds."""

from pathlib import Path
from tempfile import TemporaryDirectory

from workspace_version import workspace_version


def main():
    with TemporaryDirectory() as directory:
        root = Path(directory)
        toolchain = root / "rust-toolchain.toml"
        toolchain.write_text('[toolchain]\nchannel="1.101.0"\n')
        for version in ("0.1.0", "0.1000.0", "1.0.0-rc.3", "1.0.0"):
            (root / "Cargo.toml").write_text(
                '[workspace.package]\nrust-version="1.101.0"\n'
                f'version="{version}"\n'
            )
            assert workspace_version(root) == version
        toolchain.write_text('[toolchain]\nchannel="1.97.1"\n')
        try:
            workspace_version(root)
        except ValueError:
            pass
        else:
            raise AssertionError("toolchain drift passed")
    print("workspace version tests passed")


if __name__ == "__main__":
    main()
