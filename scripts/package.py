"""Package the chat file and installable archives from the generated library."""

import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

if __package__:
    from . import build
else:
    import build


def make_archive(files):
    """Use stable ZIP timestamps, entry order and line endings on every machine."""
    data = BytesIO()
    with ZipFile(data, "w") as archive:
        for path, content in sorted(files.items(), key=lambda item: item[0].as_posix()):
            info = ZipInfo(path.as_posix())
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, content.encode("utf-8"), compress_type=ZIP_DEFLATED)
    return data.getvalue()


def packages():
    files = dict(build.render())
    standalone = {
        path.relative_to(build.SKILLS): content for path, content in files.items()
        if path.is_relative_to(build.ROUTER)
    }
    project = {
        path: content for path, content in files.items()
        if path.is_relative_to(build.SKILLS) or path.is_relative_to(build.AGENTS)
    }
    # Keep the license inside the skill so installing never shadows a project's license.
    notice = build.read(build.ROOT / "LICENSE") + "\n"
    standalone[build.ROUTER.relative_to(build.SKILLS) / "LICENSE"] = notice
    project[build.ROUTER / "LICENSE"] = notice
    return {
        "vibe-translator.zip": make_archive(standalone),
        "VibeTranslator-codex.zip": make_archive(project),
        "VibeTranslator.txt": files[build.PORTABLE].encode("utf-8"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="directory for the downloads")
    parser.add_argument("--refresh", action="store_true", help="replace the three named downloads")
    args = parser.parse_args()
    folder = args.destination
    if build.build(build.ROOT, check=True):
        return 1
    archives = {folder / name: data for name, data in packages().items()}
    for path, data in archives.items():
        if path.is_symlink() or (path.exists() and not path.is_file()):
            parser.error(f"{path} is not a regular file.")
        if path.exists() and path.read_bytes() != data and not args.refresh:
            parser.error(f"{path} already exists. Choose a new directory or use --refresh.")
    folder.mkdir(parents=True, exist_ok=True)
    for path, data in archives.items():
        if not path.exists() or path.read_bytes() != data:
            with path.open("wb" if args.refresh else "xb") as file:
                file.write(data)
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
