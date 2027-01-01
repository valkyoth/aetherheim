"""Read the workspace release identity consistently, including candidates."""

import re
import tomllib
from pathlib import Path

NUMBER = r"(?:0|[1-9][0-9]*)"
RELEASE = re.compile(rf"{NUMBER}\.{NUMBER}\.{NUMBER}(?:-rc\.[1-9][0-9]*)?")


def version_key(version: str) -> tuple[int, ...]:
    base, _, rc = version.partition("-rc.")
    return (*map(int, base.split(".")), int(not rc), int(rc or 0))


def workspace_version(root: Path) -> str:
    with (root / "Cargo.toml").open("rb") as source:
        workspace = tomllib.load(source)["workspace"]["package"]
    with (root / "rust-toolchain.toml").open("rb") as source:
        channel = tomllib.load(source)["toolchain"]["channel"]
    if workspace["rust-version"] != channel:
        raise ValueError("workspace rust-version differs from rust-toolchain.toml")
    version = workspace["version"]
    if not RELEASE.fullmatch(version):
        raise ValueError(f"unsupported release version {version!r}")
    return version


if __name__ == "__main__":
    print(workspace_version(Path(__file__).resolve().parents[1]))
