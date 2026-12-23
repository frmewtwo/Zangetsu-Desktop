"""Copy non-system ELF dependencies of the Flutter bundle into the AppDir."""

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


appdir = Path(sys.argv[1]).resolve()
libdir = appdir / "lib"
excluded = {
    line.split("#", 1)[0].strip()
    for line in Path(sys.argv[2]).read_text().splitlines()
}
# Use the host's graphics stack and glibc as a unit.
host_library = re.compile(
    r"^(?:ld-linux[-.]|lib(?:GL|EGL|GLES|OpenGL|GLX|glapi|drm|gbm|vulkan|"
    r"nvidia|cuda|amdgpu|va|vdpau|wayland|xcb)|"
    r"lib(?:c|dl|m|mvec|pthread|rt|resolv|util|nss_[\w-]+)\.so)"
)

environment = dict(os.environ, LD_LIBRARY_PATH=str(libdir))
elfs = [appdir / "zangetsu", *sorted(libdir.glob("*.so*"))]
for binary in elfs:
    if not binary.is_file():
        continue
    listing = subprocess.check_output(
        ["ldd", str(binary)], env=environment, text=True
    )
    for line in listing.splitlines():
        name, separator, target = line.strip().partition(" => ")
        if not separator:
            continue
        if target.startswith("not found"):
            raise SystemExit(f"{binary.name}: {name} was not found")
        if name in excluded or host_library.match(name):
            continue
        destination = libdir / name
        if not destination.exists():
            source = Path(target.rsplit(" (", 1)[0])
            shutil.copy2(source, destination)

for library in libdir.iterdir():
    if host_library.match(library.name) or library.name in excluded:
        raise SystemExit(f"Unexpected host library in AppDir: {library.name}")
