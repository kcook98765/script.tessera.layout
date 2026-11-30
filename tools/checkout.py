"""Select install files from the working checkout using Git export rules."""

import os
import stat
import subprocess
from pathlib import PurePosixPath


def git(root, *args, input=None):
    result = subprocess.run(["git", "-C", str(root), *args], input=input, capture_output=True)
    if result.returncode:
        raise ValueError(f"{root}: {os.fsdecode(result.stderr).strip()}")
    return result.stdout


def check_path(name):
    if (any(part in {"", ".", ".."} for part in name.split("/"))
            or any(char in "\\:" or ord(char) < 32 for char in name)):
        raise ValueError(f"Unsafe package path: {name!r}")


def install_files(root):
    if git(root, "rev-parse", "--show-prefix").strip(b"\r\n"):
        raise ValueError(f"Use the Git checkout root: {root}")
    names = {os.fsdecode(name) for name in git(root, "ls-files", "-z", "--cached", "--others",
                                              "--exclude-standard").split(b"\0") if name}
    paths = {name: PurePosixPath(name) for name in names}
    # Git archive excludes whole subtrees when a directory has export-ignore.
    candidates = names | {parent.as_posix() for path in paths.values() for parent in path.parents
                          if parent.parts}
    query = b"".join(os.fsencode(name) + b"\0" for name in sorted(candidates))
    attrs = git(root, "check-attr", "-z", "--stdin", "export-ignore", input=query).split(b"\0")[:-1]
    excluded = {os.fsdecode(name) for name, value in zip(attrs[::3], attrs[2::3], strict=True)
                if value == b"set"}
    files = {}
    for name, relative in sorted(paths.items()):
        if name in excluded or any(parent.as_posix() in excluded for parent in relative.parents):
            continue
        check_path(name)
        path = root / relative
        for part in (*reversed(relative.parents[:-1]), relative):
            if (root / part).is_symlink():
                raise ValueError(f"Unexpected symlink: {root / part}")
        try:
            mode = path.stat().st_mode
        except (FileNotFoundError, NotADirectoryError):
            continue  # Local deletion of a tracked file.
        if not stat.S_ISREG(mode):
            raise ValueError(f"Expected a regular file: {path}")
        files[name] = path
    return files
