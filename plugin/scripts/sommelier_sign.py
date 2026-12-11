"""Ed25519 (RFC 8032) in the standard library: verify the signed knowledge-release pointer (LATEST), and sign it.

Pure Python, after the reference code in RFC 8032 section 6 (extended twisted Edwards coordinates). It is not
constant-time, which does not matter for verification (public data). Signing runs only on the maintainer's machine or in
the release workflow; keep the secret key file offline. Test vectors: RFC 8032 section 7.1 (selftest: `sommelier.py
verify-selftest`). About 15 ms per verification on a desktop CPU.
"""
import hashlib

_P = 2 ** 255 - 19
_L = 2 ** 252 + 27742317777372353535851937790883648493
_D = -121665 * pow(121666, _P - 2, _P) % _P
_SQRT_M1 = pow(2, (_P - 1) // 4, _P)


def _inv(x):
    return pow(x, _P - 2, _P)


def _add(p, q):
    a = (p[1] - p[0]) * (q[1] - q[0]) % _P
    b = (p[1] + p[0]) * (q[1] + q[0]) % _P
    c = 2 * p[3] * q[3] * _D % _P
    d = 2 * p[2] * q[2] % _P
    e, f, g, h = b - a, d - c, d + c, b + a
    return e * f % _P, g * h % _P, f * g % _P, e * h % _P


def _mul(s, p):
    q = (0, 1, 1, 0)
    while s > 0:
        if s & 1:
            q = _add(q, p)
        p = _add(p, p)
        s >>= 1
    return q


def _equal(p, q):
    return (p[0] * q[2] - q[0] * p[2]) % _P == 0 and (p[1] * q[2] - q[1] * p[2]) % _P == 0


def _recover_x(y, sign):
    if y >= _P:
        return None
    x2 = (y * y - 1) * _inv(_D * y * y + 1) % _P
    if x2 == 0:
        return None if sign else 0
    x = pow(x2, (_P + 3) // 8, _P)
    if (x * x - x2) % _P:
        x = x * _SQRT_M1 % _P
    if (x * x - x2) % _P:
        return None
    if (x & 1) != sign:
        x = _P - x
    return x


_GY = 4 * _inv(5) % _P
_GX = _recover_x(_GY, 0)
_G = (_GX, _GY, 1, _GX * _GY % _P)


def _compress(p):
    zi = _inv(p[2])
    x, y = p[0] * zi % _P, p[1] * zi % _P
    return int.to_bytes(y | ((x & 1) << 255), 32, "little")


def _decompress(b):
    if len(b) != 32:
        return None
    y = int.from_bytes(b, "little")
    sign = y >> 255
    y &= (1 << 255) - 1
    x = _recover_x(y, sign)
    return None if x is None else (x, y, 1, x * y % _P)


def _h(m):
    return int.from_bytes(hashlib.sha512(m).digest(), "little")


def _expand(secret):
    if len(secret) != 32:
        raise ValueError("an Ed25519 secret key is 32 bytes")
    d = hashlib.sha512(secret).digest()
    a = int.from_bytes(d[:32], "little")
    a &= (1 << 254) - 8
    a |= 1 << 254
    return a, d[32:]


def public_key(secret):
    return _compress(_mul(_expand(secret)[0], _G))


def sign(secret, msg):
    a, prefix = _expand(secret)
    pub = _compress(_mul(a, _G))
    r = _h(prefix + msg) % _L
    rb = _compress(_mul(r, _G))
    s = (r + _h(rb + pub + msg) % _L * a) % _L
    return rb + int.to_bytes(s, 32, "little")


def verify(public, msg, sig):
    """True only for a valid signature of msg by public (32 bytes) ; never raises on malformed input."""
    try:
        if len(public) != 32 or len(sig) != 64:
            return False
        a = _decompress(public)
        r = _decompress(sig[:32])
        s = int.from_bytes(sig[32:], "little")
        if a is None or r is None or s >= _L:
            return False
        h = _h(sig[:32] + public + msg) % _L
        return _equal(_mul(s, _G), _add(r, _mul(h, a)))
    except Exception:
        return False


# RFC 8032 section 7.1, tests 1 and 2 (secret, public, message, signature)
VECTORS = (
    ("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60",
     "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a", "",
     "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b"),
    ("4ccd089b28ff96da9db6c346ec114e0f5b8a319f35aba624da8cf6ed4fb8a6fb",
     "3d4017c3e843895a92b70aa74d1b7ebc9c982ccf2ec4968cc0cd55f12af4660c", "72",
     "92a009a9f0d4cab8720e820b5f642540a2b27b5416503f8fb3762223ebdb69da085ac1e43e15996e458f3613d0f11d8c387b2eaeb4302aeeb00d291612bb0c00"),
)


def selftest():
    """[(name, ok)] for the RFC vectors, a tampered message and a tampered signature."""
    out = []
    for i, (sk, pk, msg, sig) in enumerate(VECTORS, 1):
        sk, pk, msg, sig = (bytes.fromhex(x) for x in (sk, pk, msg, sig))
        out.append((f"RFC 8032 test {i}: public key", public_key(sk) == pk))
        out.append((f"RFC 8032 test {i}: signature", sign(sk, msg) == sig))
        out.append((f"RFC 8032 test {i}: verify", verify(pk, msg, sig)))
        out.append((f"RFC 8032 test {i}: tampered message rejected", not verify(pk, msg + b"x", sig)))
        bad = bytes([sig[0] ^ 1]) + sig[1:]
        out.append((f"RFC 8032 test {i}: tampered signature rejected", not verify(pk, msg, bad)))
    return out
