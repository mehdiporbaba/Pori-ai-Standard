"""Shared, stdlib-only safety helpers for three explicitly invoked Pori tools."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import sys

OUTPUT_LIMIT = 4096
CONTACT = 'Pori AI Standard | https://baranai.ir | Telegram: @porbaba'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def offline_guard():
    """Defense in depth, not an OS sandbox; install only in the CLI process."""
    def deny(event, args):
        if (event.startswith(('socket.', 'subprocess.', 'ctypes.')) or
                event in {'os.system', 'os.exec', 'os.spawn', 'os.posix_spawn',
                          'os.startfile', 'os.startfile/2', 'os.fork', 'os.forkpty'}):
            raise PermissionError('Network and process launch disabled in Pori local tools')
    sys.addaudithook(deny)


def checked(path, directory=None):
    path = Path(os.path.abspath(os.fspath(path)))
    # Reject UNC/device paths. A mapped drive or a remotely mounted local-looking
    # filesystem cannot be identified reliably by these portable checks.
    require(not str(path).startswith(('\\\\', '//')), 'Use a local filesystem, not UNC/device paths')
    for component in (*reversed(path.parents), path):
        info = component.lstat()
        require(not stat.S_ISLNK(info.st_mode) and not (getattr(info, 'st_file_attributes', 0) & 0x400),
                'Link or reparse point refused')
        if component != path:
            require(stat.S_ISDIR(info.st_mode), 'Non-directory ancestor')
    if directory is True:
        require(stat.S_ISDIR(info.st_mode), 'Expected directory')
    elif directory is False:
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, 'Expected single-link regular file')
    return path


def relpath(value):
    require(isinstance(value, str) and value and '\\' not in value and ':' not in value
            and '\x00' not in value and len(value) <= 512, 'Use a bounded relative POSIX path')
    p = PurePosixPath(value)
    require(not p.is_absolute() and p.parts and '..' not in p.parts and p.as_posix() == value,
            'Path must be normalized and project relative')
    require(all(not s.endswith((' ', '.')) and not any(ord(ch) < 32 for ch in s) for s in p.parts),
            'Ambiguous path component')
    return Path(*p.parts)


def signature(info):
    return (info.st_dev, info.st_ino, info.st_mode, info.st_nlink, info.st_size,
            info.st_mtime_ns, info.st_ctime_ns)


def read_bytes(path, limit):
    path = checked(path, False)
    before = path.lstat()
    require(before.st_size <= limit, 'Input byte limit exceeded; inspect original locally')
    flags = os.O_RDONLY | getattr(os, 'O_BINARY', 0) | getattr(os, 'O_NOFOLLOW', 0)
    fd = os.open(path, flags)
    with os.fdopen(fd, 'rb') as stream:
        require(signature(os.fstat(stream.fileno())) == signature(before), 'Input changed during open')
        data = stream.read(limit + 1)
        require(len(data) <= limit and len(data) == before.st_size, 'Input changed or exceeds byte limit')
        require(signature(os.fstat(stream.fileno())) == signature(before), 'Input changed during read')
    require(signature(checked(path, False).lstat()) == signature(before), 'Input replaced during read')
    return data


def digest(data):
    return hashlib.sha256(data).hexdigest()


def strict_json(data):
    def pairs(items):
        out = {}
        for k, v in items:
            require(k not in out, 'Duplicate JSON key')
            out[k] = v
        return out
    return json.loads(data.decode('utf-8'), object_pairs_hook=pairs,
                      parse_constant=lambda _: require(False, 'Non-finite JSON number'))


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=True, separators=(',', ':'), allow_nan=False) + '\n').encode('ascii')


def emit(value):
    data = json_bytes(value)
    require(len(data) <= OUTPUT_LIMIT, 'Output exceeds byte budget; narrow the request')
    sys.stdout.buffer.write(data)


def cli_error(exc):
    # Never echo exception text, paths, environment values or raw log fragments.
    emit({'status': 'refused', 'error_type': type(exc).__name__,
          'next': 'Check documented scope, limits, identity and local permissions; no automatic retry.'})
    return 2
