"""Execute the ordinary workbench CLI with DNS and socket connections blocked.

Use this after dependency installation to verify that a replay needs no model
service, tokenizer download or other runtime network access.
"""
import os
import runpy
import socket


def blocked(*args, **kwargs):
    raise RuntimeError("Network access is disabled during research-workflow replay")


def main():
    os.environ["LITELLM_LOCAL_MODEL_COST_MAP"] = "True"
    socket.socket.connect = blocked
    socket.socket.connect_ex = blocked
    socket.create_connection = blocked
    socket.getaddrinfo = blocked
    runpy.run_module("integrations.workbench.runner", run_name="__main__")


if __name__ == "__main__":
    main()
