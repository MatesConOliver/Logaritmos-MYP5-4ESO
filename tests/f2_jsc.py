"""Additional JavaScriptCore check. No browser, layout or real storage is involved."""
import ctypes as c
from ctypes.util import find_library
from pathlib import Path
import subprocess

lib = c.CDLL(find_library('javascriptcoregtk-4.1') or 'libjavascriptcoregtk-4.1.so.0')
ptr = c.c_void_p


def api(name, result, *args):
    fn = getattr(lib, name)
    fn.restype = result
    fn.argtypes = args
    return fn


create = api('JSGlobalContextCreate', ptr, ptr)
release = api('JSGlobalContextRelease', None, ptr)
string = api('JSStringCreateWithUTF8CString', ptr, c.c_char_p)
free = api('JSStringRelease', None, ptr)
evaluate = api('JSEvaluateScript', ptr, ptr, ptr, ptr, ptr, c.c_int, c.POINTER(ptr))
as_string = api('JSValueToStringCopy', ptr, ptr, ptr, ptr)
capacity = api('JSStringGetMaximumUTF8CStringSize', c.c_size_t, ptr)
read = api('JSStringGetUTF8CString', c.c_size_t, ptr, ptr, c.c_size_t)
program = subprocess.check_output(['node', Path(__file__).with_name('f2.cjs'), '--jsc'])
preamble = b"""
const results=[],console={log:x=>results.push(x)};
function assert(ok){if(!ok)throw Error('assertion failed after '+results.join(', '))}
assert.equal=(a,b)=>assert(a===b);
assert.notEqual=(a,b)=>assert(a!==b);
"""
ctx = create(None)
src = string(preamble + program + b";results.join('\\n')")
exc = ptr()
try:
    result = evaluate(ctx, src, None, None, 1, c.byref(exc))
    value = as_string(ctx, exc or result, None)
    try:
        buf = c.create_string_buffer(capacity(value))
        read(value, buf, len(buf))
        if exc:
            raise RuntimeError(buf.value.decode())
        print(buf.value.decode())
    finally:
        free(value)
finally:
    free(src)
    release(ctx)
