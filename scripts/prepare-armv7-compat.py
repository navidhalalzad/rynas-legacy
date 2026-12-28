from pathlib import Path
import shutil
import glob
import re

root = Path.home() / "rynas-legacy"
registry = Path.home() / ".cargo/registry/src"

packages = {
    "socket2": ("socket2-0.6.5", "src/sys/unix.rs"),
    "nix": ("nix-0.31.3", "src/sys/time.rs"),
    "filetime": ("filetime-0.2.29", "src/unix/utimes.rs"),
}

def source_dir(name):
    version, _ = packages[name]
    matches = list(registry.glob(f"*/{version}"))
    if not matches:
        raise RuntimeError(f"Missing dependency source: {version}")
    return matches[0]

def replace_exact(text, old, new, count, label):
    actual = text.count(old)
    if actual != count:
        raise RuntimeError(
            f"{label}: expected {count} matches, found {actual}. "
            "No partial patch should be accepted."
        )
    return text.replace(old, new)

for name, (version, relative) in packages.items():
    src = source_dir(name)
    dst = root / "vendor/armv7-compat" / name

    if dst.exists():
        shutil.rmtree(dst)

    shutil.copytree(
        src, dst,
        ignore=shutil.ignore_patterns(".git", "target")
    )

    file = dst / relative
    text = file.read_text()

    if name == "socket2":
        old = "duration.subsec_micros() as libc::suseconds_t"
        if old in text:
            text = replace_exact(
                text, old,
                "duration.subsec_micros() as _",
                1, name
            )
        elif "duration.subsec_micros() as _" not in text:
            raise RuntimeError("Unexpected socket2 timeval source")

    elif name == "nix":
        text = replace_exact(
            text,
            "tv_usec: micros as suseconds_t,",
            "tv_usec: micros as _,",
            2, "nix micros"
        )
        text = replace_exact(
            text,
            "tv_usec: microseconds,",
            "tv_usec: microseconds as _,",
            1, "nix microseconds"
        )
        text = replace_exact(
            text,
            "pub const fn tv_usec(&self) -> suseconds_t {\n"
            "        self.0.tv_usec\n"
            "    }",
            "pub const fn tv_usec(&self) -> suseconds_t {\n"
            "        self.0.tv_usec as suseconds_t\n"
            "    }",
            1, "nix getter"
        )

    elif name == "filetime":
        text = replace_exact(
            text,
            "(ft.nanoseconds() / 1000) as libc::suseconds_t",
            "(ft.nanoseconds() / 1000) as _",
            1, "filetime"
        )

    file.write_text(text)
    print(f"PATCHED: {name} -> {dst}")

manifest = root / "Cargo.toml"
cargo = manifest.read_text()

if "[patch.crates-io]" in cargo:
    raise RuntimeError(
        "Cargo.toml already contains [patch.crates-io]. "
        "Review it before adding another section."
    )

cargo += """

# ARMv7 Debian time64 compatibility patches.
# Keep these patches in the repository, not in Cargo registry cache.
[patch.crates-io]
socket2 = { path = "vendor/armv7-compat/socket2" }
nix = { path = "vendor/armv7-compat/nix" }
filetime = { path = "vendor/armv7-compat/filetime" }
"""

manifest.write_text(cargo)
print("UPDATED: Cargo.toml")
print("COMPLETE: ARMv7 compatibility patch set prepared")
