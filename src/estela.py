"""Desenfoque de movimiento: mide como se mueve cada punto entre un fotograma y sus vecinos del mismo plano y lo reparte como lo haria una camara."""
import cv2, numpy as np
cv2.setNumThreads(1)
def flujo(a, b):
    g = [cv2.cvtColor(cv2.resize(x, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2GRAY) for x in (a, b)]; d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); return cv2.GaussianBlur(d.calc(g[0], g[1], None), (0, 0), 3)
def estela(ant, im, sig, obt=.5, n=7, tope=70):
    """obt: obturador (0,5 = 180 grados). ant/sig pueden ser None en los bordes del plano"""
    h, w = im.shape[:2]; F = [f for f in ((flujo(im, sig) if sig is not None else None), (-flujo(im, ant) if ant is not None else None)) if f is not None]
    if not F: return im
    f = sum(F)/len(F)
    if len(F) == 2: f *= (np.linalg.norm(F[0]-F[1], axis=2, keepdims=True) < 8+.8*np.linalg.norm(f, axis=2, keepdims=True))     # si los dos lados no coinciden, no hay movimiento fiable
    m = np.linalg.norm(f, axis=2, keepdims=True)*4*obt
    if m.max() < 2.5: return im
    f = f*4*obt*np.clip((m-1.5)/3, 0, 1)*np.minimum(1, tope/np.maximum(m, 1e-3)); f = cv2.resize(cv2.GaussianBlur(f.astype(np.float32), (0, 0), 3), (w, h), interpolation=cv2.INTER_LINEAR); X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); s = np.zeros(im.shape, np.float32)
    for k in np.linspace(-.5, .5, n, dtype=np.float32): s += cv2.remap(im, X+f[..., 0]*k, Y+f[..., 1]*k, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    return np.clip(s/n+.5, 0, 255).astype(np.uint8)
