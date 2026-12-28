"""Clean the grain out of a render with Intel's Open Image Denoise, which ships inside Blender."""
import ctypes as C, glob, os, numpy as np
_L = None
def lib():
    global _L
    if _L is None:
        import bpy; d = [p for p in (os.path.dirname(bpy.__file__) + '/lib/', *glob.glob(os.path.dirname(bpy.__file__) + '/**/lib/', recursive=True), *[q + '/bpy/lib/' for q in __import__('sys').path]) if glob.glob(p + 'libOpenImageDenoise.so.2*')][0]; C.CDLL(d + 'libOpenImageDenoise_core.so.2.5.0', C.RTLD_GLOBAL) if os.path.exists(d + 'libOpenImageDenoise_core.so.2.5.0') else None; _L = C.CDLL(glob.glob(d + 'libOpenImageDenoise.so.2*')[0], C.RTLD_GLOBAL); P, S, I, B, Z = C.c_void_p, C.c_char_p, C.c_int, C.c_bool, C.c_size_t
        for n, r, a in (('NewDevice', P, [I]), ('CommitDevice', None, [P]), ('NewFilter', P, [P, S]), ('SetSharedFilterImage', None, [P, S, P, I, Z, Z, Z, Z, Z]), ('SetFilterBool', None, [P, S, B]), ('CommitFilter', None, [P]), ('ExecuteFilter', None, [P]), ('ReleaseFilter', None, [P]), ('GetDeviceError', I, [P, C.POINTER(S)])): f = getattr(_L, 'oidn' + n); f.restype = r; f.argtypes = a
        _L.dev = _L.oidnNewDevice(0); _L.oidnCommitDevice(_L.dev)
    return _L
def clean(rgb, alb=None, nor=None):
    o = lib(); h, w = rgb.shape[:2]; keep = []; f = o.oidnNewFilter(o.dev, b'RT'); out = np.zeros((h, w, 3), np.float32)
    def put(n, a): a = np.ascontiguousarray(a, np.float32); keep.append(a); o.oidnSetSharedFilterImage(f, n, a.ctypes.data, 3, w, h, 0, 0, 0)
    put(b'color', rgb)
    if alb is not None: put(b'albedo', np.clip(alb, 0, 1))
    if nor is not None: put(b'normal', nor)
    o.oidnSetSharedFilterImage(f, b'output', out.ctypes.data, 3, w, h, 0, 0, 0); o.oidnSetFilterBool(f, b'hdr', True); o.oidnCommitFilter(f); o.oidnExecuteFilter(f); e = C.c_char_p(); 
    if o.oidnGetDeviceError(o.dev, C.byref(e)): raise RuntimeError(e.value)
    o.oidnReleaseFilter(f); return np.maximum(out, 0)
