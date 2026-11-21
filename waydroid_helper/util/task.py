# pyright: reportUnknownVariableType=false
# pyright: reportUnknownVariableType=false
# pyright: reportUnknownArgumentType=false
# pyright: reportMissingParameterType=false
# pyright: reportUnknownParameterType=false
# pyright: reportUnknownMemberType=false

import asyncio
from collections.abc import Coroutine
from typing import Any, TypeVar

from waydroid_helper.util.log import logger

T = TypeVar('T')

class Task:
    _instance: 'Task|None' = None
    background_tasks: set[asyncio.Task[Any]]|None = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(Task, cls).__new__(cls, *args, **kwargs)
            cls._instance.background_tasks = set()
        return cls._instance

    def create_task(self, coro: Coroutine[Any, Any, T]) -> asyncio.Task[T]:
        if self.background_tasks is None:
            self.background_tasks = set()
        task = asyncio.create_task(coro)
        self.background_tasks.add(task)
        task.add_done_callback(self._on_task_done)
        return task

    def _on_task_done(self, task: asyncio.Task[Any]) -> None:
        # 后台任务不 await，异常默认静默丢失；这里至少落一条日志
        if self.background_tasks is not None:
            self.background_tasks.discard(task)
        if task.cancelled():
            return
        exc = task.exception()
        if exc is not None:
            logger.error("Background task failed: %r", exc, exc_info=exc)
