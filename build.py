import argparse
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path


def main():
    source_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Build and package the mod.")
    parser.add_argument(
        "--game-dir",
        type=Path,
        default=source_dir.parent,
        help="game directory containing MelonLoader (default: parent of the script directory)",
    )
    game_root = parser.parse_args().game_dir.expanduser().resolve()
    managed = game_root / "MelonLoader" / "Managed"
    references = [
        managed / "mscorlib.dll",
        managed / "System.dll",
        managed / "System.Core.dll",
        managed / "netstandard.dll",
        game_root / "MelonLoader" / "MelonLoader.dll",
        managed / "UnityEngine.CoreModule.dll",
        managed / "UnhollowerBaseLib.dll",
        managed / "Il2Cppmscorlib.dll",
    ]
    for reference in references:
        if not reference.is_file():
            raise RuntimeError(
                f"Missing {reference}. Install MelonLoader 0.5.7 and launch "
                "the game once to generate IL2CPP bindings."
            )

    dotnet = shutil.which("dotnet")
    if dotnet is None:
        raise RuntimeError("No .NET SDK found. Install a .NET SDK to build the mod.")
    result = subprocess.run(
        [dotnet, "--list-sdks"], check=True, stdout=subprocess.PIPE, text=True
    )
    sdks = result.stdout.splitlines()
    if not sdks:
        raise RuntimeError("No .NET SDK found. Install a .NET SDK to build the mod.")
    match = re.fullmatch(r"(\S+) \[(.+)\]", sdks[-1])
    if not match:
        raise RuntimeError(f"Cannot parse .NET SDK information: {sdks[-1]}")
    compiler = Path(match.group(2)) / match.group(1) / "Roslyn" / "bincore" / "csc.dll"
    if not compiler.is_file():
        raise RuntimeError(f"C# compiler not found: {compiler}")

    dist = source_dir / "dist"
    dist.mkdir(exist_ok=True)
    dll = dist / "BlindVolumesDisabler.dll"
    archive_path = dist / "BlindVolumesDisabler.zip"
    temporary_zip = dist / "BlindVolumesDisabler.tmp.zip"
    compiler_args = ["/nologo", "/target:library", "/nostdlib+", f"/out:{dll}"]
    compiler_args.extend(f"/reference:{reference}" for reference in references)
    compiler_args.append(str(source_dir / "BlindVolumesDisabler.cs"))
    subprocess.run([dotnet, str(compiler), *compiler_args], check=True)

    temporary_file = temporary_zip.open("xb")
    try:
        with temporary_file:
            with zipfile.ZipFile(
                temporary_file, "w", compression=zipfile.ZIP_DEFLATED
            ) as archive:
                archive.write(dll, "Mods/BlindVolumesDisabler.dll")
        temporary_zip.replace(archive_path)
    finally:
        temporary_zip.unlink(missing_ok=True)
    print(f"Built {dll}")
    print(f"Packaged {archive_path}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, subprocess.CalledProcessError) as error:
        print(f"Build failed: {error}", file=sys.stderr)
        sys.exit(1)
