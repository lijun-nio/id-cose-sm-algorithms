#!/usr/bin/env python3
"""Generate the examples of draft-liao-cose-sm-algorithms.

Self-contained: SM3 comes from hashlib (OpenSSL), everything else (SM4,
the modes of operation, SM2, CBOR) is implemented here so that the output
can be cross-checked against independent implementations (see check.sh).

Usage: gen_examples.py OUTDIR
"""

import base64
import hashlib
import hmac
import json
import os
import sys

# ---------------------------------------------------------------------------
# Code points. These are the values suggested to IANA in the draft. If IANA
# assigns different values, update them here and regenerate the examples.
# ---------------------------------------------------------------------------
CRV_SM2 = 260

ALG_SM2_SM3 = -269
ALG_SM2_ENC_SM3 = -270
ALG_DIRECT_HKDF_SM3 = -271
ALG_SM3 = -272
ALG_SM4_CTR = -65528
ALG_SM4_CBC = -65527
ALG_SM4_GCM = 256
ALG_SM4_CCM_16_64_128 = 257
ALG_SM4_CCM_16_128_128 = 258
ALG_SM4_CCM_64_64_128 = 259
ALG_SM4_CCM_64_128_128 = 260
ALG_HMAC_SM3_64 = 261
ALG_HMAC_SM3 = 262

# JOSE algorithm names and curve name.
JOSE_CRV_SM2 = "curveSM2"
JOSE_SM2_SM3 = "SM2-SM3"
JOSE_HS_SM3 = "HS-SM3"
JOSE_SM4GCM = "SM4GCM"
JOSE_SM2_ENC = "SM2-ENC-SM3"

ALG_NAMES = {
    ALG_SM2_SM3: "SM2-SM3",
    ALG_SM2_ENC_SM3: "SM2-ENC-SM3",
    ALG_DIRECT_HKDF_SM3: "direct+HKDF-SM3",
    ALG_SM3: "SM3",
    ALG_SM4_CTR: "SM4-CTR",
    ALG_SM4_CBC: "SM4-CBC",
    ALG_SM4_GCM: "SM4-GCM",
    ALG_SM4_CCM_16_64_128: "SM4-CCM-16-64-128",
    ALG_SM4_CCM_16_128_128: "SM4-CCM-16-128-128",
    ALG_SM4_CCM_64_64_128: "SM4-CCM-64-64-128",
    ALG_SM4_CCM_64_128_128: "SM4-CCM-64-128-128",
    ALG_HMAC_SM3_64: "HMAC-SM3/64",
    ALG_HMAC_SM3: "HMAC-SM3",
}


def sm3(data):
    return hashlib.new("sm3", data).digest()


# ---------------------------------------------------------------------------
# SM4 (GB/T 32907-2016)
# ---------------------------------------------------------------------------
SBOX = bytes.fromhex(
    "d690e9fecce13db716b614c228fb2c05"
    "2b679a762abe04c3aa44132649860699"
    "9c4250f491ef987a33540b43edcfac62"
    "e4b31ca9c908e89580df94fa758f3fa6"
    "4707a7fcf37317ba83593c19e6854fa8"
    "686b81b27164da8bf8eb0f4b70569d35"
    "1e240e5e6358d1a225227c3b01217887"
    "d40046579fd327524c3602e7a0c4c89e"
    "eabf8ad240c738b5a3f7f2cef96115a1"
    "e0ae5da49b341a55ad933230f58cb1e3"
    "1df6e22e8266ca60c02923ab0d534e6f"
    "d5db3745defd8e2f03ff6a726d6c5b51"
    "8d1baf92bbddbc7f11d95c411f105ad8"
    "0ac13188a5cd7bbd2d74d012b8e5b4b0"
    "8969974a0c96777e65b9f109c56ec684"
    "18f07dec3adc4d2079ee5f3ed7cb3948")
FK = (0xA3B1BAC6, 0x56AA3350, 0x677D9197, 0xB27022DC)
CK = [int.from_bytes(bytes(((4 * i + j) * 7) & 0xFF for j in range(4)), "big")
      for i in range(32)]


def _rotl(x, n):
    return ((x << n) | (x >> (32 - n))) & 0xFFFFFFFF


def _tau(x):
    return int.from_bytes(bytes(SBOX[b] for b in x.to_bytes(4, "big")), "big")


def _t(x):
    b = _tau(x)
    return b ^ _rotl(b, 2) ^ _rotl(b, 10) ^ _rotl(b, 18) ^ _rotl(b, 24)


def _t_key(x):
    b = _tau(x)
    return b ^ _rotl(b, 13) ^ _rotl(b, 23)


class SM4:
    def __init__(self, key):
        assert len(key) == 16
        k = [int.from_bytes(key[4 * i:4 * i + 4], "big") ^ FK[i]
             for i in range(4)]
        self.rk = []
        for i in range(32):
            k.append(k[i] ^ _t_key(k[i + 1] ^ k[i + 2] ^ k[i + 3] ^ CK[i]))
            self.rk.append(k[-1])

    def _crypt(self, block, rk):
        x = [int.from_bytes(block[4 * i:4 * i + 4], "big") for i in range(4)]
        for i in range(32):
            x.append(x[i] ^ _t(x[i + 1] ^ x[i + 2] ^ x[i + 3] ^ rk[i]))
        return b"".join(v.to_bytes(4, "big") for v in reversed(x[-4:]))

    def encrypt_block(self, block):
        return self._crypt(block, self.rk)

    def decrypt_block(self, block):
        return self._crypt(block, self.rk[::-1])


def xor(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def ctr_keystream(cipher, counter_block, length, inc_bits=128):
    out = b""
    ctr = int.from_bytes(counter_block, "big")
    mask = (1 << inc_bits) - 1
    while len(out) < length:
        out += cipher.encrypt_block(ctr.to_bytes(16, "big"))
        ctr = (ctr & ~mask) | (((ctr & mask) + 1) & mask)
    return out[:length]


def sm4_ctr(key, iv, data):
    return xor(data, ctr_keystream(SM4(key), iv, len(data)))


def sm4_cbc_encrypt(key, iv, data):
    pad = 16 - len(data) % 16
    data += bytes([pad]) * pad
    c = SM4(key)
    out, prev = b"", iv
    for i in range(0, len(data), 16):
        prev = c.encrypt_block(xor(data[i:i + 16], prev))
        out += prev
    return out


def _gf_mult(x, y):
    r = 0xE1 << 120
    z, v = 0, y
    for i in range(127, -1, -1):
        if (x >> i) & 1:
            z ^= v
        v = (v >> 1) ^ r if v & 1 else v >> 1
    return z


def _ghash(h, aad, ct):
    def blocks(d):
        d += b"\x00" * (-len(d) % 16)
        return [int.from_bytes(d[i:i + 16], "big") for i in range(0, len(d), 16)]
    y = 0
    lens = (8 * len(aad)).to_bytes(8, "big") + (8 * len(ct)).to_bytes(8, "big")
    for b in blocks(aad) + blocks(ct) + [int.from_bytes(lens, "big")]:
        y = _gf_mult(y ^ b, h)
    return y.to_bytes(16, "big")


def sm4_gcm_encrypt(key, nonce, aad, pt):
    assert len(nonce) == 12
    c = SM4(key)
    h = int.from_bytes(c.encrypt_block(b"\x00" * 16), "big")
    j0 = nonce + b"\x00\x00\x00\x01"
    ct = xor(pt, ctr_keystream(c, (int.from_bytes(j0, "big") + 1).to_bytes(16, "big"),
                               len(pt), 32))
    tag = xor(c.encrypt_block(j0), _ghash(h, aad, ct))
    return ct + tag


def sm4_ccm_encrypt(key, nonce, aad, pt, tag_len):
    q = 15 - len(nonce)
    c = SM4(key)
    flags = (0x40 if aad else 0) | (((tag_len - 2) // 2) << 3) | (q - 1)
    b = bytes([flags]) + nonce + len(pt).to_bytes(q, "big")
    if aad:
        assert len(aad) < 0xFF00
        a = len(aad).to_bytes(2, "big") + aad
        a += b"\x00" * (-len(a) % 16)
    else:
        a = b""
    p = pt + b"\x00" * (-len(pt) % 16)
    mac = b"\x00" * 16
    for blk in [b] + [(a + p)[i:i + 16] for i in range(0, len(a + p), 16)]:
        mac = c.encrypt_block(xor(mac, blk))
    a0 = bytes([q - 1]) + nonce + b"\x00" * q
    ks = ctr_keystream(c, a0, 16 + len(pt))
    return xor(pt, ks[16:]) + xor(mac[:tag_len], ks[:tag_len])


def hkdf_sm3(ikm, salt, info, length):
    prk = hmac.new(salt or b"\x00" * 32, ikm, "sm3").digest()
    okm, t, i = b"", b"", 1
    while len(okm) < length:
        t = hmac.new(prk, t + info + bytes([i]), "sm3").digest()
        okm += t
        i += 1
    return okm[:length]


# ---------------------------------------------------------------------------
# SM2 (GB/T 32918)
# ---------------------------------------------------------------------------
P = 0xFFFFFFFEFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF00000000FFFFFFFFFFFFFFFF
A = 0xFFFFFFFEFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF00000000FFFFFFFFFFFFFFFC
B = 0x28E9FA9E9D9F5E344D5A9E4BCF6509A7F39789F515AB8F92DDBCBD414D940E93
N = 0xFFFFFFFEFFFFFFFFFFFFFFFFFFFFFFFF7203DF6B21C6052B53BBF40939D54123
GX = 0x32C4AE2C1F1981195F9904466A39C9948FE30BBFF2660BE1715A4589334C74C7
GY = 0xBC3736A2F4F6779C59BDCEE36B692153D0A9877CC62A474002DF32E52139F0A0
G = (GX, GY)


def ec_add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    if p1[0] == p2[0] and (p1[1] + p2[1]) % P == 0:
        return None
    if p1 == p2:
        lam = (3 * p1[0] * p1[0] + A) * pow(2 * p1[1], -1, P) % P
    else:
        lam = (p2[1] - p1[1]) * pow(p2[0] - p1[0], -1, P) % P
    x = (lam * lam - p1[0] - p2[0]) % P
    return x, (lam * (p1[0] - x) - p1[1]) % P


def ec_mul(k, pt):
    r = None
    while k:
        if k & 1:
            r = ec_add(r, pt)
        pt = ec_add(pt, pt)
        k >>= 1
    return r


def i2b(x, n=32):
    return x.to_bytes(n, "big")


DEFAULT_ID = b"1234567812345678"


def sm2_za(pub, ident=DEFAULT_ID):
    return sm3((8 * len(ident)).to_bytes(2, "big") + ident + i2b(A) + i2b(B)
               + i2b(GX) + i2b(GY) + i2b(pub[0]) + i2b(pub[1]))


def sm2_sign(d, msg, k):
    pub = ec_mul(d, G)
    e = int.from_bytes(sm3(sm2_za(pub) + msg), "big")
    x1 = ec_mul(k, G)[0]
    r = (e + x1) % N
    assert r != 0 and r + k != N
    s = pow(1 + d, -1, N) * (k - r * d) % N
    assert s != 0
    return i2b(r) + i2b(s)


def sm2_verify(pub, msg, sig):
    r, s = int.from_bytes(sig[:32], "big"), int.from_bytes(sig[32:], "big")
    e = int.from_bytes(sm3(sm2_za(pub) + msg), "big")
    t = (r + s) % N
    x1 = ec_add(ec_mul(s, G), ec_mul(t, pub))[0]
    return (e + x1) % N == r


def sm2_kdf(z, klen):
    out, ct = b"", 1
    while len(out) < klen:
        out += sm3(z + ct.to_bytes(4, "big"))
        ct += 1
    return out[:klen]


def sm2_encrypt(pub, msg, k):
    x1, y1 = ec_mul(k, G)
    x2, y2 = ec_mul(k, pub)
    t = sm2_kdf(i2b(x2) + i2b(y2), len(msg))
    assert any(t)
    c1 = b"\x04" + i2b(x1) + i2b(y1)
    c3 = sm3(i2b(x2) + msg + i2b(y2))
    return c1 + c3 + xor(msg, t)


# ---------------------------------------------------------------------------
# Minimal deterministic CBOR encoder and diagnostic printer
# ---------------------------------------------------------------------------
class Comment:
    """A value carrying a comment for the diagnostic notation."""

    def __init__(self, value, comment):
        self.value, self.comment = value, comment


class Tag:
    def __init__(self, tag, value):
        self.tag, self.value = tag, value


def _head(major, n):
    if n < 24:
        return bytes([major << 5 | n])
    for ai, size in ((24, 1), (25, 2), (26, 4), (27, 8)):
        if n < 1 << (8 * size):
            return bytes([major << 5 | ai]) + n.to_bytes(size, "big")
    raise ValueError(n)


def enc(v):
    if isinstance(v, Comment):
        return enc(v.value)
    if isinstance(v, Tag):
        return _head(6, v.tag) + enc(v.value)
    if v is None:
        return b"\xf6"
    if v is True:
        return b"\xf5"
    if v is False:
        return b"\xf4"
    if isinstance(v, int):
        return _head(0, v) if v >= 0 else _head(1, -1 - v)
    if isinstance(v, bytes):
        return _head(2, len(v)) + v
    if isinstance(v, str):
        b = v.encode()
        return _head(3, len(b)) + b
    if isinstance(v, list):
        return _head(4, len(v)) + b"".join(enc(x) for x in v)
    if isinstance(v, dict):
        items = sorted(((enc(k), k, x) for k, x in v.items()), key=lambda t: t[0])
        return _head(5, len(v)) + b"".join(ek + enc(x) for ek, _, x in items)
    raise TypeError(v)


def _key(k):
    return k.value if isinstance(k, Comment) else k


def diag(v, indent=0, width=56):
    pad = "  " * indent
    if isinstance(v, Comment):
        return diag(v.value, indent, width) + " / " + v.comment + " /"
    if isinstance(v, Tag):
        return "%d(\n%s  %s\n%s)" % (v.tag, pad, diag(v.value, indent + 1), pad)
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, str):
        return '"%s"' % v
    if isinstance(v, bytes):
        h = v.hex()
        room = width - 2 * indent - 3
        if len(h) <= room:
            return "h'%s'" % h
        room -= room % 2
        lines = [h[i:i + room] for i in range(0, len(h), room)]
        return ("h'" + lines[0] + "".join("\n" + pad + "  " + ln for ln in lines[1:])
                + "'")
    if isinstance(v, list):
        if not v:
            return "[]"
        inner = [pad + "  " + diag(x, indent + 1, width) for x in v]
        return "[\n" + ",\n".join(inner) + "\n" + pad + "]"
    if isinstance(v, dict):
        if not v:
            return "{}"
        items = sorted(v.items(), key=lambda t: enc(_key(t[0])))
        inner = []
        for k, x in items:
            if isinstance(k, Comment):
                ks = "%s / %s /" % (diag(k.value), k.comment)
            else:
                ks = diag(k)
            inner.append("%s  %s: %s" % (pad, ks, diag(x, indent + 1, width)))
        return "{\n" + ",\n".join(inner) + "\n" + pad + "}"
    raise TypeError(v)


def hexdump(b, width=64):
    h = b.hex()
    return "\n".join(h[i:i + width] for i in range(0, len(h), width))


def alg(a):
    return Comment(a, ALG_NAMES[a])


def lbl(k, name):
    return Comment(k, name)


def hdr(**kw):
    names = {"alg": 1, "kid": 4, "iv": 5, "partial_iv": 6, "salt": -20}
    return {lbl(names[k], k): v for k, v in kw.items()}


def ec2_key(pub, d=None, kid=None, alg_value=None):
    key = {lbl(1, "kty"): Comment(2, "EC2"), lbl(-1, "crv"): Comment(CRV_SM2, "curveSM2"),
           lbl(-2, "x"): i2b(pub[0]), lbl(-3, "y"): i2b(pub[1])}
    if kid is not None:
        key[lbl(2, "kid")] = kid
    if alg_value is not None:
        key[lbl(3, "alg")] = alg(alg_value)
    if d is not None:
        key[lbl(-4, "d")] = i2b(d)
    return key


def sym_key(k, kid):
    return {lbl(1, "kty"): Comment(4, "Symmetric"), lbl(2, "kid"): kid, lbl(-1, "k"): k}


# ---------------------------------------------------------------------------
# JOSE helpers
# ---------------------------------------------------------------------------
def b64u(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def jhdr(obj):
    """Compact JSON, members in the given order."""
    return json.dumps(obj, separators=(",", ":"))


def jpretty(obj):
    return json.dumps(obj, indent=2)


def wrap(s, width=64):
    return "\n".join(s[i:i + width] for i in range(0, len(s), width))


def jwk_ec(pub, d=None, kid=None, alg_name=None):
    key = {"kty": "EC", "crv": JOSE_CRV_SM2}
    if kid is not None:
        key["kid"] = kid
    if alg_name is not None:
        key["alg"] = alg_name
    key["x"] = b64u(i2b(pub[0]))
    key["y"] = b64u(i2b(pub[1]))
    if d is not None:
        key["d"] = b64u(i2b(d))
    return key


# ---------------------------------------------------------------------------
# Examples
# ---------------------------------------------------------------------------
def h(s):
    return bytes.fromhex(s)


PAYLOAD = b"This is the content."

# Fixed "random" values so that the examples are reproducible.
SIGN_D = int.from_bytes(sm3(b"COSE GM example signing key"), "big") % (N - 1)
SIGN_K = int.from_bytes(sm3(b"COSE GM example signing nonce"), "big") % (N - 1)
ENC_D = int.from_bytes(sm3(b"COSE GM example encryption key"), "big") % (N - 1)
ENC_K = int.from_bytes(sm3(b"COSE GM example encryption nonce"), "big") % (N - 1)
SYM_KEY = h("849b57219dae48de646d07dbb533566e")
MAC_KEY = h("849b57219dae48de646d07dbb533566e976686457c1491be3a76dcea6c427188")
CEK = h("2b1d4f5e7a9c0b3d6e8f1a2c4b5d7e90")
NONCE_12 = h("02d1f7e6f26c43d4868d87ce")
NONCE_13 = h("89f52f65a1c580933b5261a72f")
NONCE_7 = h("89f52f65a1c580")
IV_16 = h("89f52f65a1c580933b5261a76c9e5b1a")
# Each SM2 operation in the JOSE examples uses its own k: reusing k across
# signatures (or encryptions) under the same key would reveal secrets.
JWS_K = int.from_bytes(sm3(b"JOSE SM example signing nonce"), "big") % (N - 1)
JWE_K = int.from_bytes(sm3(b"JOSE SM example encryption nonce"), "big") % (N - 1)
JWE_CEK = h("5a2c0b8e1f3d4c6a7b9e8d0f2a4c6e81")


def write(outdir, name, text):
    with open(os.path.join(outdir, name), "w") as f:
        f.write(text.rstrip("\n") + "\n")


def emit(outdir, name, obj):
    write(outdir, name + ".diag", diag(obj))
    write(outdir, name + ".hex", hexdump(enc(obj)))


def self_test():
    c = SM4(h("0123456789abcdeffedcba9876543210"))
    blk = c.encrypt_block(h("0123456789abcdeffedcba9876543210"))
    assert blk.hex() == "681edf34d206965e86b3e94f536e4246"
    assert c.decrypt_block(blk).hex() == "0123456789abcdeffedcba9876543210"
    assert sm3(b"abc").hex() == ("66c7f0f462eeedd9d1f2d46bdc10e4e2"
                                 "4167c4875cf2f7a2297da02b8f4ba8e0")
    assert ec_mul(N, G) is None
    assert (GY * GY - GX ** 3 - A * GX - B) % P == 0
    key = h("0123456789abcdeffedcba9876543210")
    iv = h("00001234567800000000abcd")
    pt = h("aaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbccccccccccccccccdddddddddddddddd"
           "eeeeeeeeeeeeeeeeffffffffffffffffeeeeeeeeeeeeeeeeaaaaaaaaaaaaaaaa")
    aad = h("feedfacedeadbeeffeedfacedeadbeefabaddad2")
    assert sm4_gcm_encrypt(key, iv, aad, pt).hex() == (
        "17f399f08c67d5ee19d0dc9969c4bb7d5fd46fd3756489069157b282bb200735"
        "d82710ca5c22f0ccfa7cbf93d496ac15a56834cbcf98c397b4024a2691233b8d"
        "83de3541e4c2b58177e065a9bf7b62ec")
    assert sm4_ccm_encrypt(key, iv, aad, pt, 16).hex() == (
        "48af93501fa62adbcd414cce6034d895dda1bf8f132f042098661572e7483094"
        "fd12e518ce062c98acee28d95df4416bed31a2f04476c18bb40c84a74b97dc5b"
        "16842d4fa186f56ab33256971fa110f4")


def main(outdir):
    self_test()
    os.makedirs(outdir, exist_ok=True)
    vec = []  # raw values for check.sh

    # --- SM2 signature -----------------------------------------------------
    pub = ec_mul(SIGN_D, G)
    kid = b"sm2-sign@example.com"
    emit(outdir, "key-sm2-sign", ec2_key(pub, SIGN_D, kid, ALG_SM2_SM3))
    prot = enc({1: ALG_SM2_SM3})
    tbs = enc(["Signature1", prot, b"", PAYLOAD])
    sig = sm2_sign(SIGN_D, tbs, SIGN_K)
    assert sm2_verify(pub, tbs, sig)
    emit(outdir, "sign1-sm2", Tag(18, [Comment(prot, "{1: %d}" % ALG_SM2_SM3),
                                      hdr(kid=kid), PAYLOAD, sig]))
    write(outdir, "sign1-sm2.tbs", hexdump(tbs))
    vec += ["SIGN_D=%064x" % SIGN_D, "SIGN_TBS=" + tbs.hex(), "SIGN_SIG=" + sig.hex()]

    # --- HMAC-SM3 ----------------------------------------------------------
    kid = b"our-secret"
    emit(outdir, "key-sym-mac", sym_key(MAC_KEY, kid))
    for name, a, tlen in (("mac0-hmac-sm3", ALG_HMAC_SM3, 32),
                          ("mac0-hmac-sm3-64", ALG_HMAC_SM3_64, 8)):
        prot = enc({1: a})
        tbm = enc(["MAC0", prot, b"", PAYLOAD])
        tag = hmac.new(MAC_KEY, tbm, "sm3").digest()[:tlen]
        emit(outdir, name, Tag(17, [Comment(prot, "{1: %d}" % a), hdr(kid=kid),
                                    PAYLOAD, tag]))
        write(outdir, name + ".tbm", hexdump(tbm))
        vec += ["MAC_TBM_%d=%s" % (tlen, tbm.hex()), "MAC_TAG_%d=%s" % (tlen, tag.hex())]

    # --- SM4 AEAD ----------------------------------------------------------
    kid = b"our-secret2"
    emit(outdir, "key-sym-enc", sym_key(SYM_KEY, kid))
    for name, a, nonce, tlen in (
            ("encrypt0-sm4-gcm", ALG_SM4_GCM, NONCE_12, 16),
            ("encrypt0-sm4-ccm-16-64-128", ALG_SM4_CCM_16_64_128, NONCE_13, 8),
            ("encrypt0-sm4-ccm-16-128-128", ALG_SM4_CCM_16_128_128, NONCE_13, 16),
            ("encrypt0-sm4-ccm-64-64-128", ALG_SM4_CCM_64_64_128, NONCE_7, 8),
            ("encrypt0-sm4-ccm-64-128-128", ALG_SM4_CCM_64_128_128, NONCE_7, 16)):
        prot = enc({1: a})
        aad = enc(["Encrypt0", prot, b""])
        if a == ALG_SM4_GCM:
            ct = sm4_gcm_encrypt(SYM_KEY, nonce, aad, PAYLOAD)
        else:
            ct = sm4_ccm_encrypt(SYM_KEY, nonce, aad, PAYLOAD, tlen)
        emit(outdir, name, Tag(16, [Comment(prot, "{1: %d}" % a),
                                    hdr(kid=kid, iv=nonce), ct]))
        write(outdir, name + ".aad", hexdump(aad))
        vec += ["%s_CT=%s" % (name.upper().replace("-", "_"), ct.hex())]

    # --- SM4-CTR / SM4-CBC (protected header is empty) ---------------------
    ct = sm4_ctr(SYM_KEY, IV_16, PAYLOAD)
    emit(outdir, "encrypt0-sm4-ctr", Tag(16, [b"", hdr(alg=alg(ALG_SM4_CTR), kid=kid,
                                                      iv=IV_16), ct]))
    vec += ["CTR_CT=" + ct.hex()]
    ct = sm4_cbc_encrypt(SYM_KEY, IV_16, PAYLOAD)
    emit(outdir, "encrypt0-sm4-cbc", Tag(16, [b"", hdr(alg=alg(ALG_SM4_CBC), kid=kid,
                                                      iv=IV_16), ct]))
    vec += ["CBC_CT=" + ct.hex()]

    # --- SM2 key transport + SM4-GCM ---------------------------------------
    rpub = ec_mul(ENC_D, G)
    kid = b"sm2-enc@example.com"
    emit(outdir, "key-sm2-enc", ec2_key(rpub, ENC_D, kid, ALG_SM2_ENC_SM3))
    wrapped = sm2_encrypt(rpub, CEK, ENC_K)
    prot = enc({1: ALG_SM4_GCM})
    aad = enc(["Encrypt", prot, b""])
    ct = sm4_gcm_encrypt(CEK, NONCE_12, aad, PAYLOAD)
    emit(outdir, "encrypt-sm2-enc", Tag(96, [
        Comment(prot, "{1: %d}" % ALG_SM4_GCM), hdr(iv=NONCE_12), ct,
        [[b"", hdr(alg=alg(ALG_SM2_ENC_SM3), kid=kid), wrapped]]]))
    vec += ["ENC_D=%064x" % ENC_D, "ENC_CEK=" + CEK.hex(), "ENC_WRAPPED=" + wrapped.hex()]
    write(outdir, "encrypt-sm2-enc.cek", hexdump(CEK))

    # --- direct+HKDF-SM3 + SM4-GCM -----------------------------------------
    salt = b"aabbccddeeffgghh"
    rprot = enc({1: ALG_DIRECT_HKDF_SM3})
    ctx = enc([ALG_SM4_GCM, [None, None, None], [None, None, None], [128, rprot]])
    cek = hkdf_sm3(MAC_KEY, salt, ctx, 16)
    prot = enc({1: ALG_SM4_GCM})
    aad = enc(["Encrypt", prot, b""])
    ct = sm4_gcm_encrypt(cek, NONCE_12, aad, PAYLOAD)
    emit(outdir, "encrypt-direct-hkdf-sm3", Tag(96, [
        Comment(prot, "{1: %d}" % ALG_SM4_GCM), hdr(iv=NONCE_12), ct,
        [[Comment(rprot, "{1: %d}" % ALG_DIRECT_HKDF_SM3),
          hdr(salt=salt, kid=b"our-secret"), b""]]]))
    write(outdir, "encrypt-direct-hkdf-sm3.context", hexdump(ctx))
    write(outdir, "encrypt-direct-hkdf-sm3.cek", hexdump(cek))

    # --- COSE_Hash value ---------------------------------------------------
    write(outdir, "hash-sm3", diag([Comment(ALG_SM3, "SM3"), sm3(PAYLOAD)]))

    # --- JOSE --------------------------------------------------------------
    write(outdir, "jwk-sm2-sign.json",
          jpretty(jwk_ec(pub, SIGN_D, "sm2-sign@example.com", JOSE_SM2_SM3)))
    write(outdir, "jwk-sm2-enc.json",
          jpretty(jwk_ec(rpub, ENC_D, "sm2-enc@example.com", JOSE_SM2_ENC)))
    write(outdir, "jwk-oct-mac.json", jpretty(
        {"kty": "oct", "kid": "our-secret", "alg": JOSE_HS_SM3, "k": b64u(MAC_KEY)}))
    payload = b64u(PAYLOAD)

    # JWS with SM2-SM3
    ph = jhdr({"alg": JOSE_SM2_SM3, "kid": "sm2-sign@example.com"})
    si = (b64u(ph.encode()) + "." + payload).encode()
    sig = sm2_sign(SIGN_D, si, JWS_K)
    assert sm2_verify(pub, si, sig)
    write(outdir, "jws-sm2-sm3.header", ph)
    write(outdir, "jws-sm2-sm3.jws", wrap(si.decode() + "." + b64u(sig)))
    vec += ["JWS_SI=" + si.hex(), "JWS_SIG=" + sig.hex()]

    # JWS with HS-SM3
    ph = jhdr({"alg": JOSE_HS_SM3, "kid": "our-secret"})
    si = (b64u(ph.encode()) + "." + payload).encode()
    tag = hmac.new(MAC_KEY, si, "sm3").digest()
    write(outdir, "jws-hs-sm3.header", ph)
    write(outdir, "jws-hs-sm3.jws", wrap(si.decode() + "." + b64u(tag)))
    vec += ["JWS_HS_SI=" + si.hex(), "JWS_HS_TAG=" + tag.hex()]

    # JWE with SM2-ENC-SM3 and SM4GCM
    ph = jhdr({"alg": JOSE_SM2_ENC, "enc": JOSE_SM4GCM, "kid": "sm2-enc@example.com"})
    eph = b64u(ph.encode())
    wrapped = sm2_encrypt(rpub, JWE_CEK, JWE_K)
    out = sm4_gcm_encrypt(JWE_CEK, NONCE_12, eph.encode(), PAYLOAD)
    ct, tag = out[:-16], out[-16:]
    write(outdir, "jwe-sm2-enc.header", ph)
    write(outdir, "jwe-sm2-enc.cek", hexdump(JWE_CEK))
    write(outdir, "jwe-sm2-enc.jwe", wrap(".".join(
        [eph, b64u(wrapped), b64u(NONCE_12), b64u(ct), b64u(tag)])))
    vec += ["JWE_CEK=" + JWE_CEK.hex(), "JWE_WRAPPED=" + wrapped.hex()]

    write(outdir, "vectors.env", "\n".join(vec))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "examples")
