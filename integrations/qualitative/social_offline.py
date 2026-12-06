"""Load SocialSciKit's optional-tokenizer fallback for a headless coding run."""
from __future__ import annotations

import builtins
import importlib.util
import sys
from threading import Lock

_LOCK = Lock()


def load_offline_client_module(source):
    """Keep optional token accounting local to the module that requests it.

    The pinned llm_client imports and downloads cl100k_base at module import,
    even if no client is ever constructed. Use its upstream ImportError
    fallback. Other scientific packages retain their regular import behavior.
    """
    name = "socialscikit.core.llm_client"
    with _LOCK:
        if name in sys.modules:
            return

        def import_optional(name, *args, **kwargs):
            if name == "tiktoken":
                raise ModuleNotFoundError("token accounting is unused by headless ICR/consensus")
            return builtins.__import__(name, *args, **kwargs)

        spec = importlib.util.spec_from_file_location(name, source)
        module = importlib.util.module_from_spec(spec)
        module.__dict__["__builtins__"] = {**vars(builtins), "__import__": import_optional}
        sys.modules[name] = module
        try:
            spec.loader.exec_module(module)
        except BaseException:
            del sys.modules[name]
            raise
