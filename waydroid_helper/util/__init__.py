import os

from .abx_reader import AbxReader
from .log import logger
from .subprocess_manager import SubprocessError, SubprocessJob, SubprocessManager
from .task import Task
from .template import template
from .adb_helper import AdbHelper
from .weak_ref import \
    connect_weakly  # pyright: ignore[reportUnknownVariableType]


def privilege_prefix() -> str:
    """提权命令前缀。

    默认使用 ``pkexec``。没有 polkit 认证代理的会话（例如直接跑在
    niri + sudo 环境的机器）可通过 ``WAYDROID_HELPER_PRIVILEGE`` 覆盖，
    例如 ``sudo -A`` 配合 ``SUDO_ASKPASS``。
    """
    return os.environ.get("WAYDROID_HELPER_PRIVILEGE", "pkexec")


__all__ = [
    'logger',
    'SubprocessError',
    'SubprocessJob',
    'SubprocessManager',
    'Task',
    'connect_weakly',
    'template',
    'AbxReader',
    'AdbHelper',
    'privilege_prefix',
]
