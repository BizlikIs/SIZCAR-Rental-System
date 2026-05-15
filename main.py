from __future__ import annotations

import os
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path

from PyQt5.QtWidgets import QApplication

from arayuz import SIZCARWindow
from veritabani import DatabaseManager


APP_NAME = "SIZCAR"


@dataclass(frozen=True)
class RuntimePaths:
    bundled_base: Path
    data_dir: Path
    assets_dir: Path
    db_path: Path


def bundled_base_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(getattr(sys, "_MEIPASS", Path(sys.executable).resolve().parent))
    return Path(__file__).resolve().parent


def default_data_dir() -> Path:
    override = os.environ.get("SIZCAR_DATA_DIR")
    if override:
        return Path(override)
    if sys.platform.startswith("win"):
        root = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local")
        return root / APP_NAME
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Application Support" / APP_NAME
    return Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share") / APP_NAME


def copy_seed_assets(source: Path, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    if not source.exists() or source.resolve() == destination.resolve():
        return
    for file_path in source.rglob("*"):
        if not file_path.is_file():
            continue
        target = destination / file_path.relative_to(source)
        if target.exists():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(file_path, target)


def prepare_runtime_paths(
    bundled_base: Path | None = None,
    data_dir: Path | None = None,
) -> RuntimePaths:
    resolved_bundle = Path(bundled_base) if bundled_base is not None else bundled_base_dir()
    resolved_data = Path(data_dir) if data_dir is not None else default_data_dir()
    resolved_data.mkdir(parents=True, exist_ok=True)
    assets_dir = resolved_data / "assets"
    copy_seed_assets(resolved_bundle / "assets", assets_dir)
    return RuntimePaths(
        bundled_base=resolved_bundle,
        data_dir=resolved_data,
        assets_dir=assets_dir,
        db_path=resolved_data / "sizcar.sqlite3",
    )


def main() -> int:
    paths = prepare_runtime_paths()
    db = DatabaseManager(paths.db_path, assets_dir=paths.assets_dir)
    db.initialize()

    app = QApplication(sys.argv)
    app.setApplicationName("SIZCAR")
    window = SIZCARWindow(db, paths.assets_dir)
    window.show()
    return app.exec_()


if __name__ == "__main__":
    raise SystemExit(main())
