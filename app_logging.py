# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Andreas Rottmann

"""Zentrale, dateibasierte Fehlerprotokollierung für Vektorrazor.

Die Anwendung wird unter Windows als ``--windowed``-EXE ausgeliefert. In
diesem Modus ist keine Konsole sichtbar, daher werden auch unbehandelte
Fehler in eine Logdatei geschrieben.
"""

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler
import os
from pathlib import Path
import sys
import threading
from typing import Optional, Type


APP_NAME = "Vektorrazor"
_LOG_FILE: Optional[Path] = None


def log_directory() -> Path:
    """Return a writable per-user log directory, including for a frozen EXE."""
    local_app_data = os.environ.get("LOCALAPPDATA")
    if local_app_data:
        return Path(local_app_data) / APP_NAME / "logs"
    return Path.home() / ".local" / "share" / APP_NAME / "logs"


def configure_logging() -> Path:
    """Configure a rotating UTF-8 log file once and return its path."""
    global _LOG_FILE
    if _LOG_FILE is not None:
        return _LOG_FILE

    directory = log_directory()
    try:
        directory.mkdir(parents=True, exist_ok=True)
        log_file = directory / "vektorrazor.log"
        handler = RotatingFileHandler(
            log_file,
            maxBytes=2 * 1024 * 1024,
            backupCount=4,
            encoding="utf-8",
        )
    except OSError:
        # Ein Start darf nicht wegen eines nicht beschreibbaren Profils scheitern.
        # Der temporäre Ordner ist als letzter Ausweg auch in einer EXE verfügbar.
        fallback_dir = Path(os.environ.get("TEMP", ".")) / APP_NAME
        fallback_dir.mkdir(parents=True, exist_ok=True)
        log_file = fallback_dir / "vektorrazor.log"
        handler = RotatingFileHandler(
            log_file,
            maxBytes=2 * 1024 * 1024,
            backupCount=4,
            encoding="utf-8",
        )

    handler.setFormatter(
        logging.Formatter("%(asctime)s | %(levelname)-8s | %(threadName)s | %(name)s | %(message)s")
    )
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)
    root_logger.addHandler(handler)
    _LOG_FILE = log_file
    logging.getLogger(__name__).info(
        "Log gestartet | Python=%s | frozen=%s | executable=%s",
        sys.version.split()[0],
        bool(getattr(sys, "frozen", False)),
        sys.executable,
    )
    return log_file


def get_log_file() -> Path:
    """Return the active log file, configuring logging lazily if required."""
    return _LOG_FILE if _LOG_FILE is not None else configure_logging()


def install_global_exception_hooks() -> None:
    """Persist exceptions from the main thread and worker threads to the log."""
    def handle_exception(
        exc_type: Type[BaseException],
        exc_value: BaseException,
        exc_traceback: object,
    ) -> None:
        if issubclass(exc_type, KeyboardInterrupt):
            return
        logging.getLogger("unhandled").critical(
            "Unbehandelter Fehler im Hauptthread",
            exc_info=(exc_type, exc_value, exc_traceback),
        )

    sys.excepthook = handle_exception

    def handle_thread_exception(args: threading.ExceptHookArgs) -> None:
        if issubclass(args.exc_type, KeyboardInterrupt):
            return
        logging.getLogger("unhandled").critical(
            "Unbehandelter Fehler im Thread %s",
            args.thread.name if args.thread else "unbekannt",
            exc_info=(args.exc_type, args.exc_value, args.exc_traceback),
        )

    threading.excepthook = handle_thread_exception


def install_tk_exception_handler(root: object) -> None:
    """Route exceptions raised by Tk callbacks to the persistent log."""
    def report_callback_exception(
        exc_type: Type[BaseException],
        exc_value: BaseException,
        exc_traceback: object,
    ) -> None:
        logging.getLogger("tkinter").exception(
            "Unbehandelter Fehler in einem GUI-Callback",
            exc_info=(exc_type, exc_value, exc_traceback),
        )

    setattr(root, "report_callback_exception", report_callback_exception)
