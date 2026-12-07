"""Shared, read-only safety controls for the optional efficiency preview."""
import argparse
from contextlib import contextmanager
import os
import re
import sys
sys.dont_write_bytecode = True
from pori_local import checked, cli_error, emit, offline_guard, require, signature

MIB = 1024 * 1024
SHA = re.compile(r'[a-f0-9]{64}\Z')
HEAD = re.compile(r'(?:[a-f0-9]{40}|[a-f0-9]{64})\Z')


class Parser(argparse.ArgumentParser):
    def error(self, message):
        emit({'status': 'refused', 'error_type': 'ArgumentError', 'next': 'Use --help; check arguments locally.'})
        raise SystemExit(2)


@contextmanager
def stream_file(path, limit):
    path = checked(path, False)
    before = path.lstat()
    require(before.st_size <= limit, 'File exceeds read budget')
    fd = os.open(path, os.O_RDONLY | getattr(os, 'O_BINARY', 0) | getattr(os, 'O_NOFOLLOW', 0))
    with os.fdopen(fd, 'rb') as f:
        require(signature(os.fstat(f.fileno())) == signature(before), 'Input changed during open')
        yield f, before.st_size
        require(signature(os.fstat(f.fileno())) == signature(before), 'Input changed during read')
    require(signature(checked(path, False).lstat()) == signature(before), 'Input replaced during read')


def lines(f, expected, max_line, max_lines):
    total = number = 0
    while True:
        line = f.readline(max_line + 1)
        if not line:
            break
        total += len(line)
        number += 1
        require(len(line) <= max_line and total <= expected and number <= max_lines, 'Line or file budget exceeded')
        yield number, line
    require(total == expected, 'Incomplete or changed input')


def cli(main):
    offline_guard()
    try:
        emit(main())
        return 0
    except (OSError, ValueError, TypeError, KeyError, SyntaxError, RecursionError, OverflowError) as exc:
        return cli_error(exc)
