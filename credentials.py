"""Windows Credential Manager: per-user API keys, never in settings JSON."""
import ctypes as C
from ctypes import wintypes as W
import sys

PREFIX = 'GhostType/API/'
PROVIDERS = ('openrouter', 'groq')

class Credential(C.Structure):
    _fields_ = [('Flags', W.DWORD), ('Type', W.DWORD), ('TargetName', W.LPWSTR),
                ('Comment', W.LPWSTR), ('LastWritten', W.FILETIME),
                ('CredentialBlobSize', W.DWORD), ('CredentialBlob', C.POINTER(C.c_ubyte)),
                ('Persist', W.DWORD), ('AttributeCount', W.DWORD),
                ('Attributes', C.c_void_p), ('TargetAlias', W.LPWSTR), ('UserName', W.LPWSTR)]


def target(provider):
    if provider not in PROVIDERS:
        raise ValueError('Unknown AI provider.')
    return PREFIX + provider


def api():
    if sys.platform != 'win32':
        raise RuntimeError('Windows Credential Manager is only available on Windows.')
    lib = C.WinDLL('advapi32', use_last_error=True)
    for name, args, result in (
        ('CredReadW', [W.LPCWSTR, W.DWORD, W.DWORD, C.POINTER(C.POINTER(Credential))], W.BOOL),
        ('CredWriteW', [C.POINTER(Credential), W.DWORD], W.BOOL),
        ('CredDeleteW', [W.LPCWSTR, W.DWORD, W.DWORD], W.BOOL),
        ('CredFree', [C.c_void_p], None),
    ):
        f = getattr(lib, name); f.argtypes = args; f.restype = result
    return lib


def read_key(provider):
    name = target(provider); lib = api(); ptr = C.POINTER(Credential)()
    if not lib.CredReadW(name, 1, 0, C.byref(ptr)):
        if C.get_last_error() == 1168: return None
        raise RuntimeError('Could not read API key from Windows Credential Manager.')
    try:
        return C.string_at(ptr.contents.CredentialBlob, ptr.contents.CredentialBlobSize).decode('utf-8')
    finally:
        lib.CredFree(ptr)


def save_key(provider, key):
    name = target(provider); key = key.strip()
    if not key or len(key) > 512 or not key.isascii() or any(ch.isspace() or not ch.isprintable() for ch in key):
        raise ValueError('Enter a valid API key without spaces (maximum 512 characters).')
    lib = api(); raw = key.encode('utf-8'); blob = (C.c_ubyte * len(raw)).from_buffer_copy(raw)
    cred = Credential(); cred.Type = 1; cred.TargetName = name
    cred.CredentialBlobSize = len(raw); cred.CredentialBlob = C.cast(blob, C.POINTER(C.c_ubyte))
    cred.Persist = 2; cred.UserName = provider
    try:
        if not lib.CredWriteW(C.byref(cred), 0):
            raise RuntimeError('Could not save API key in Windows Credential Manager.')
    finally:
        C.memset(blob, 0, len(raw))


def delete_key(provider):
    name = target(provider); lib = api()
    if not lib.CredDeleteW(name, 1, 0) and C.get_last_error() != 1168:
        raise RuntimeError('Could not remove API key from Windows Credential Manager.')
