---
title: "COSE and JOSE Registrations for ShangMi (SM) Cryptographic Algorithms"
abbrev: "COSE and JOSE ShangMi Algorithms"
category: info
docname: draft-liao-cose-sm-algorithms-latest
submissiontype: IETF
number:
date:
consensus: true
v: 3
area: "Security"
workgroup: "CBOR Object Signing and Encryption"
keyword:
 - JOSE
 - COSE
 - SM2
 - SM3
 - SM4
 - ShangMi
 - curveSM2
author:
 -
    fullname: Lijun Liao
    organization: NIO Inc.
    country: China
    email: lijun.liao@nio.io
 -
    fullname: Guilin Wang
    organization: Huawei Int. Pte Ltd
    country: Singapore
    email: wang.guilin@huawei.com
 -
    fullname: Heng Cai
    organization: Alibaba Cloud
    country: China
    email: caiheng.cai@alibaba-inc.com
 -
    fullname: Xinyuan Zhai
    organization: TrustAsia
    country: China
    email: edwin.zhai@trustasia.com

normative:
  RFC2104:
  RFC7515:
  RFC7516:
  RFC7517:
  RFC7518:
  RFC5869:
  RFC9052:
  RFC9053:
  RFC9054:
  RFC9459:
  RFC9864:
  ISO-SM2:
    title: "IT Security techniques -- Digital signatures with appendix -- Part 3: Discrete logarithm based mechanisms"
    author:
      org: International Organization for Standardization
    date: 2018-11
    seriesinfo:
      ISO/IEC: 14888-3:2018
    target: https://www.iso.org/standard/76382.html
  ISO-SM3:
    title: "IT Security techniques -- Hash-functions -- Part 3: Dedicated hash-functions"
    author:
      org: International Organization for Standardization
    date: 2018-10
    seriesinfo:
      ISO/IEC: 10118-3:2018
    target: https://www.iso.org/standard/67116.html
  ISO-SM4:
    title: "Information technology -- Security techniques -- Encryption algorithms -- Part 3: Block ciphers -- Amendment 1: SM4"
    author:
      org: International Organization for Standardization
    date: 2021-06
    seriesinfo:
      ISO/IEC: 18033-3:2010/Amd 1:2021
    target: https://www.iso.org/standard/81564.html
  GBT.32918.1-2016:
    title: "Information security technology --- Public key cryptographic algorithm SM2 based on elliptic curves --- Part 1: General"
    author:
      org: Standardization Administration of the People's Republic of China
    date: 2017-03
    seriesinfo:
      GB/T: 32918.1-2016
  GBT.32918.4-2016:
    title: "Information security technology --- Public key cryptographic algorithm SM2 based on elliptic curves --- Part 4: Public key encryption algorithm"
    author:
      org: Standardization Administration of the People's Republic of China
    date: 2017-03
    seriesinfo:
      GB/T: 32918.4-2016
  GBT.32918.5-2017:
    title: "Information security technology --- Public key cryptographic algorithm SM2 based on elliptic curves --- Part 5: Parameter definition"
    author:
      org: Standardization Administration of the People's Republic of China
    date: 2017-12
    seriesinfo:
      GB/T: 32918.5-2017
  GMT.0006-2023:
    title: "Cryptographic application identifier criterion specification"
    author:
      org: State Cryptography Administration
    date: 2023-12
    seriesinfo:
      GM/T: 0006-2023
  GMT.0009-2023:
    title: "SM2 cryptography algorithm application specification"
    author:
      org: State Cryptography Administration
    date: 2023-12
    seriesinfo:
      GM/T: 0009-2023
  GCM:
    title: "Recommendation for Block Cipher Modes of Operation: Galois/Counter Mode (GCM) and GMAC"
    author:
      name: Morris Dworkin
    date: 2007-11
    seriesinfo:
      NIST Special Publication: 800-38D
      DOI: 10.6028/NIST.SP.800-38D
  CCM:
    title: "Recommendation for Block Cipher Modes of Operation: the CCM Mode for Authentication and Confidentiality"
    author:
      name: Morris Dworkin
    date: 2004-05
    seriesinfo:
      NIST Special Publication: 800-38C
      DOI: 10.6028/NIST.SP.800-38C
informative:
  RFC3610:
  RFC9360:
  I-D.ietf-suit-manifest:
  RFC9068:
  RFC7519:
  RFC8392:
  RFC9124:
  RFC9711:
  RFC8812:
  RFC8613:
  RFC9203:
  RFC9528:
  RFC9964:
  RFC8126:
  RFC8998:
  RFC9861:
  I-D.irtf-cfrg-aead-limits:
  GBT.32905-2016:
    title: "Information security technology --- SM3 cryptographic hash algorithm"
    author:
      org: Standardization Administration of the People's Republic of China
    date: 2017-03
    seriesinfo:
      GB/T: 32905-2016
  GBT.32907-2016:
    title: "Information security technology --- SM4 block cipher algorithm"
    author:
      org: Standardization Administration of the People's Republic of China
    date: 2017-03
    seriesinfo:
      GB/T: 32907-2016
  GBT.32918.2-2016:
    title: "Information security technology --- Public key cryptographic algorithm SM2 based on elliptic curves --- Part 2: Digital signature algorithm"
    author:
      org: Standardization Administration of the People's Republic of China
    date: 2017-03
    seriesinfo:
      GB/T: 32918.2-2016
  VEHICLE-CRYPTO:
    title: "Technical requirements for vehicle cryptography application (draft for comments)"
    author:
      org: Ministry of Industry and Information Technology of the People's Republic of China and State Cryptography Administration
    date: 2026-07
    seriesinfo:
      GB: XXXXX-XXXX
  CRYPTO-LAW:
    title: "Cryptography Law of the People's Republic of China"
    author:
      org: Standing Committee of the National People's Congress
    date: 2019-10-26
  GBT.39786-2021:
    title: "Information security technology --- Baseline for information system cryptography application"
    author:
      org: State Administration for Market Regulation and Standardization Administration of the People's Republic of China
    date: 2021-03
    seriesinfo:
      GB/T: 39786-2021
  GBT.38636-2020:
    title: "Information security technology --- Transport layer cryptography protocol (TLCP)"
    author:
      org: Standardization Administration of the People's Republic of China
    date: 2020-04
    seriesinfo:
      GB/T: 38636-2020
  IANA.JOSE:
    title: "JSON Object Signing and Encryption (JOSE)"
    author:
      org: IANA
    target: https://www.iana.org/assignments/jose
  IANA.COSE:
    title: "CBOR Object Signing and Encryption (COSE)"
    author:
      org: IANA
    target: https://www.iana.org/assignments/cose

--- abstract

This document registers code points for the use of the Chinese
ShangMi (SM) cryptographic algorithms with CBOR Object Signing and
Encryption (COSE) and JSON Object Signing and Encryption (JOSE): the
elliptic curve curveSM2, the SM2 digital signature algorithm with the
SM3 hash function, SM2 public key encryption for content key
transport, HMAC-SM3, and the SM4 block cipher in GCM mode. For COSE,
it additionally registers the SM3 hash function, key derivation with
HKDF-SM3, and SM4 in CCM mode.

--- middle

# Introduction

The ShangMi (SM) algorithms are a set of cryptographic algorithms
published by the Chinese government and adopted by ISO/IEC: the
elliptic curve public key algorithm SM2 {{ISO-SM2}}, the hash function
SM3 {{ISO-SM3}}, and the block cipher SM4 {{ISO-SM4}}. {{RFC8998}}
specifies how these algorithms are used in TLS 1.3.

CBOR Object Signing and Encryption (COSE) {{RFC9052}} {{RFC9053}}
uses algorithm identifiers and elliptic curve identifiers registered in
the "COSE Algorithms" and "COSE Elliptic Curves" registries
{{IANA.COSE}}. No identifiers for the ShangMi algorithms have been
registered so far. The same holds for JSON Object Signing and
Encryption (JOSE) {{RFC7515}} {{RFC7516}} {{RFC7517}} {{RFC7518}} and
its "JSON Web Signature and Encryption Algorithms" and "JSON Web Key
Elliptic Curve" registries {{IANA.JOSE}}. This document fills that
gap: it defines how the SM algorithms are used with COSE and with
JOSE and requests the corresponding registrations. Like {{RFC8812}}
and {{RFC9864}}, it covers both COSE and JOSE in one document.

This document follows the patterns established by earlier COSE
algorithm documents: {{RFC9053}} for signature, MAC, content
encryption, and key distribution algorithms; {{RFC9054}} and
{{RFC9861}} for hash functions; and {{RFC9864}} for fully-specified
algorithm identifiers.

The COSE algorithms defined in this document are:

| Name               | Section                     | Purpose                  |
|:-------------------|:----------------------------|:-------------------------|
| SM2-SM3            | {{sm2-sm3}}                 | Signature                |
| SM3                | {{sm3}}                     | Hash                     |
| HMAC-SM3           | {{hmac-sm3}}                | MAC                      |
| SM4-GCM            | {{sm4-gcm}}                 | Content encryption, AEAD |
| SM4-CCM-16-64-128  | {{sm4-ccm}}                 | Content encryption, AEAD |
| SM4-CCM-16-128-128 | {{sm4-ccm}}                 | Content encryption, AEAD |
| direct+HKDF-SM3    | {{direct-hkdf-sm3}}         | Key derivation           |
| SM2-ENC-SM3        | {{sm2-enc-sm3}}             | Key transport            |
{: #algorithms-defined title="COSE Algorithms Defined in This Document"}

The JOSE algorithms defined in this document are:

| Name          | Usage | Section                 | Purpose                  |
|:--------------|:------|:------------------------|:-------------------------|
| SM2-SM3       | alg   | {{jose-sm2-sm3}}        | JWS signature            |
| HS-SM3        | alg   | {{jose-hs-sm3}}         | JWS MAC                  |
| SM4GCM        | enc   | {{jose-sm4gcm}}         | JWE content encryption   |
| SM2-ENC-SM3   | alg   | {{jose-sm2-enc}}        | JWE key encryption       |
{: #jose-algorithms-defined title="JOSE Algorithms Defined in This Document"}

In addition, this document registers the elliptic curve curveSM2 for
both COSE ({{curvesm2}}) and JOSE ({{jose-curvesm2}}).

The following algorithms are intentionally not defined in this
document:

* HMAC-SM3 with a truncated tag, the counterpart of HMAC 256/64 in
  {{RFC9053}}: no use in COSE is known, and the constrained protocols
  OSCORE {{RFC8613}} and EDHOC {{RFC9528}} do not use COSE MAC
  algorithms.

* SM4 in CTR and CBC mode, the counterparts of AES-CTR and AES-CBC in
  {{RFC9459}}: these modes provide no integrity protection and are
  only suitable for special cases in which integrity is provided by
  another mechanism.

* SM4 in CBC mode combined with HMAC-SM3 for JWE, the counterpart of
  A128CBC-HS256 in {{RFC7518}}: this combination is not specified
  anywhere else, and SM4GCM covers the use case.

* SM4-CCM variants other than those with L = 16 ({{sm4-ccm}}).

These algorithms can be specified in a separate document if a need
arises.

## Motivation {#motivation}

In China, the use of the SM algorithms is promoted by law and by
national standards. The Cryptography Law of the People's Republic of
China {{CRYPTO-LAW}} establishes the framework for commercial
cryptography, and national standards such as {{GBT.39786-2021}}
specify the basic requirements for the use of cryptography in
information systems, based on the SM algorithms. Products and
services deployed in China are therefore often required, or at least
recommended, to protect data with the SM algorithms. Without
registered code points, such deployments cannot use COSE and JOSE in
an interoperable way and resort to private-use or proprietary
identifiers.

A prominent example is the intelligent and connected vehicle. The
draft mandatory national standard "Technical requirements for vehicle
cryptography application" {{VEHICLE-CRYPTO}}, proposed by the Ministry
of Industry and Information Technology and the State Cryptography
Administration, requires that the cryptographic algorithms used in
vehicles conform to national, industry, or international
cryptographic standards and meet the requirements of the national
cryptography administration. It requires digital signatures or
message authentication codes for, among others, secure boot,
software updates, remote control, diagnostics, and communication with
cloud platforms, and it requires encryption to protect important data
and sensitive personal information.

COSE is particularly well suited to the vehicle. Many electronic
control units (ECUs) are constrained devices, and in-vehicle networks
such as CAN and CAN FD carry only small frames at limited bandwidth.
The compact binary encoding of CBOR and the small overhead of COSE
fit these conditions better than text-based formats. COSE can be used
in the vehicle, for example, for:

* verifying the authenticity and integrity of firmware and software
  during secure boot and software updates, including over-the-air
  updates, with Software Updates for Internet of Things (SUIT)
  manifests {{I-D.ietf-suit-manifest}}, which implement the SUIT
  information model {{RFC9124}} and are protected with COSE;

* protecting the integrity of the records of event data recorders
  and of the data recording systems for automated driving, and of
  security logs, with COSE_Sign1 or COSE_Mac0;

* protecting messages between ECUs, and between ECUs and diagnostic
  tools, with OSCORE {{RFC8613}}, with keys established by EDHOC
  {{RFC9528}};

* carrying authorization for diagnostic and remote control access in
  CBOR Web Tokens (CWTs) {{RFC8392}}; and

* attesting the state of ECUs with Entity Attestation Tokens
  {{RFC9711}}.

JOSE, on the other hand, is widely used in the interaction between
vehicles, cloud platforms such as telematics service provider (TSP)
and over-the-air update (OTA) platforms, mobile applications, and
third-party services, which is mostly based on HTTP and JSON. Typical
uses are:

* access tokens for the APIs of cloud platforms, such as OAuth 2.0
  access tokens in the JSON Web Token (JWT) format {{RFC7519}}
  {{RFC9068}};

* signing remote control commands that are issued by a mobile
  application and relayed through a cloud platform to the vehicle,
  with JWS; and

* encrypting important data and sensitive personal information sent
  from the vehicle to the cloud platform, with JWE.

Transport security such as TLS or TLCP {{GBT.38636-2020}} protects data only between the
endpoints of each connection. COSE and JOSE protect the objects
themselves, so that the protection is maintained end to end across
intermediaries such as cloud platforms, and while the data is stored.

The code points registered by this document allow these technologies
to be used with the SM algorithms.

## Requirements Notation and Conventions

{::boilerplate bcp14-tagged}

## Terminology

The terms "COSE_Key", "COSE_Sign1", "COSE_Mac0", "COSE_Encrypt0",
"COSE_Encrypt", "COSE_recipient", "Sig_structure", "MAC_structure",
"Enc_structure", and "COSE_KDF_Context" are used as defined in
{{RFC9052}} and {{RFC9053}}. The terms "JWS Signing Input", "JWS
Signature", "JWE Encrypted Key", "JWE Initialization Vector", "JWE
Ciphertext", "JWE Authentication Tag", and "Additional Authenticated
Data (AAD)" are used as defined in {{RFC7515}} and {{RFC7516}}.

COSE key operation values are given by their name in Table 5 of
{{RFC9052}}, followed by their integer value in parentheses, e.g.,
"MAC create" (9). In a COSE_Key, the "key_ops" parameter contains the
integer values.

SM3(x):
: The SM3 hash of the octet string x, a 32-octet value.

x \|\| y:
: The concatenation of the octet strings x and y.

I2OSP(x, l):
: The big-endian, l-octet representation of the non-negative
  integer x.

# The Elliptic Curve curveSM2 {#curvesm2}

The elliptic curve curveSM2 is the 256-bit prime field Weierstrass
curve y^2 = x^3 + ax + b defined in {{GBT.32918.5-2017}} and
{{ISO-SM2}}. It is the curve that {{RFC8998}} uses for signatures and
key exchange in TLS 1.3, and this document uses the same name. The
curve is also known as sm2p256v1 and is identified by the object
identifier 1.2.156.10197.1.301 {{GMT.0006-2023}}. Its parameters are:

~~~
p  = FFFFFFFE FFFFFFFF FFFFFFFF FFFFFFFF
     FFFFFFFF 00000000 FFFFFFFF FFFFFFFF
a  = FFFFFFFE FFFFFFFF FFFFFFFF FFFFFFFF
     FFFFFFFF 00000000 FFFFFFFF FFFFFFFC
b  = 28E9FA9E 9D9F5E34 4D5A9E4B CF6509A7
     F39789F5 15AB8F92 DDBCBD41 4D940E93
n  = FFFFFFFE FFFFFFFF FFFFFFFF FFFFFFFF
     7203DF6B 21C6052B 53BBF409 39D54123
Gx = 32C4AE2C 1F198119 5F990446 6A39C994
     8FE30BBF F2660BE1 715A4589 334C74C7
Gy = BC3736A2 F4F6779C 59BDCEE3 6B692153
     D0A9877C C62A4740 02DF32E5 2139F0A0
h  = 1
~~~
{: title="Parameters of curveSM2"}

Here p is the field prime, a and b are the curve coefficients, n is
the order of the base point G = (Gx, Gy), and h is the cofactor.

## COSE Key Representation {#sm2-key}

Keys on curveSM2 use the "EC2" key type defined in Section 7.1 of
{{RFC9053}}. The "crv" key parameter is set to curveSM2 (TBD1). The
"x", "y", and "d" parameters each contain a 32-octet value, encoded as
specified for EC2 keys in {{RFC9053}}. Point compression ("y" encoded
as a Boolean) MAY be used as specified there.

The same curveSM2 key pair SHOULD NOT be used with both SM2-SM3 and
SM2-ENC-SM3. A COSE_Key
for curveSM2 SHOULD contain the "alg" parameter to restrict the key to
one algorithm.

# Signature Algorithm {#signatures}

## SM2 with SM3 {#sm2-sm3}

This section defines the use of the SM2 digital signature algorithm
{{ISO-SM2}} {{GBT.32918.2-2016}} on curveSM2 with the SM3 hash
function. The algorithm identifier is fully specified in the sense of
{{RFC9864}}: it determines both the curve and the hash function.

| Name | Value | Description |
| :--- | :--- | :--- |
| SM2-SM3 | TBD2 | SM2 signature using curveSM2 and SM3 |
{: title="SM2 Signature Algorithm Value"}

### Distinguishing Identifier {#sm2-id}

The SM2 signature algorithm hashes a value Z, which binds the signature
to the public key and to a distinguishing identifier ID of the signer:

~~~
Z = SM3(ENTL || ID || a || b || Gx || Gy || xA || yA)
~~~

ENTL is the bit length of ID, encoded as a 2-octet big-endian
integer. a, b, Gx, and Gy are the curve parameters from {{curvesm2}},
and (xA, yA) is the signer's public key. All of these field elements
are encoded as 32-octet big-endian values.

For COSE, ID MUST be the 16-octet ASCII string "1234567812345678"
(0x31, 0x32, ..., 0x38, 0x31, ..., 0x38), which is the default
identifier defined in {{GMT.0009-2023}}. This document does not
define a way to signal a different identifier.

This follows the approach taken for other COSE signature algorithms
whose underlying primitive accepts an additional context input:
ML-DSA-44, ML-DSA-65, and ML-DSA-87 {{RFC9964}} require the "ctx"
parameter to be the empty string, and Ed448 {{RFC9053}} {{RFC9864}}
provides no means to signal a context, so the empty context is
used. For SM2, the default identifier plays the role of the empty
context: it is the value that SM2 implementations use when no
identifier is configured, so it ensures interoperability. Domain
separation and binding to application data are achieved, as for the
other COSE signature algorithms, through the protected header
parameters and the external_aad of the Sig_structure ({{RFC9052}}).

This differs from TLS 1.3, where Section 3.2.1 of {{RFC8998}}
requires the protocol-specific identifier "TLSv1.3+GM+Cipher+Suite"
for the signatures in the handshake and uses the default identifier
only to verify certificates. COSE and JOSE use the default
identifier, as certificates do, so that SM2-SM3 can be used with any
SM2 implementation without configuring an identifier.

### Signing and Verification

Signing a COSE object with SM2-SM3 uses the procedure in Section 4.4
of {{RFC9052}}. The message M to be signed is the encoded
Sig_structure (ToBeSigned). The signer:

1. computes e = SM3(Z \|\| M), interpreted as a big-endian integer;

2. generates a fresh random integer k in \[1, n-1\] and computes
   (x1, y1) = \[k\]G;

3. computes r = (e + x1) mod n. If r = 0 or r + k = n, it returns to
   step 2;

4. computes s = ((1 + dA)^-1 \* (k - r \* dA)) mod n, where dA is the
   private key. If s = 0, it returns to step 2.

The signature is the 64-octet string I2OSP(r, 32) \|\| I2OSP(s, 32).
This is the same encoding as for ECDSA in Section 2.1 of {{RFC9053}}.
The signature is not ASN.1 DER encoded.

The verifier checks that r and s are in \[1, n-1\], computes e as
above, t = (r + s) mod n, and (x1', y1') = \[s\]G + \[t\]PA, where PA
is the public key. The signature is valid if (e + x1') mod n = r and
t is not 0.

The SM3 hash over Z \|\| M is part of the signature algorithm.
Implementations whose cryptographic interface takes a precomputed hash
MUST pass e = SM3(Z \|\| M) to that interface, not SM3(M).

### Key Requirements

When a COSE key is used with SM2-SM3, the following checks are made:

* The "kty" field MUST be present and MUST be "EC2".

* The "crv" field MUST be present and MUST be curveSM2.

* If the "alg" field is present, it MUST be SM2-SM3.

* If the "key_ops" field is present, it MUST include "sign" (1) when
  signing and "verify" (2) when verifying.

# Hash Algorithm {#sm3}

This section registers the SM3 hash function {{ISO-SM3}}
{{GBT.32905-2016}} for use with COSE, for example in the hash
structures of {{RFC9054}} or in the COSE_CertHash structure of
{{RFC9360}}. SM3 produces a 256-bit hash value.

| Name | Value | Description |
| :--- | :--- | :--- |
| SM3 | TBD3 | SM3 256-bit Hash |
{: title="SM3 Hash Algorithm Value"}

SM3 does not take a key. As specified for the hash functions in
{{RFC9054}}, the COSE capabilities array for SM3 is therefore empty
(see Section 8 of {{RFC9053}}). This differs from the "COSE
Algorithms" registry, which lists \[kty\] for the hash functions of
{{RFC9054}}, as filled in by Section 10.2 of {{RFC9053}}, and for the
XOFs of {{RFC9861}}.

# Message Authentication Code Algorithm {#hmac-sm3}

This section defines the use of HMAC {{RFC2104}} with the SM3 hash
function. HMAC-SM3 is used as described for HMAC in Section 3.1 of
{{RFC9053}}, with SM3 in place of the SHA-2 hash function.

| Name | Value | Description |
| :--- | :--- | :--- |
| HMAC-SM3 | TBD4 | HMAC w/ SM3 |
{: title="HMAC-SM3 Algorithm Value"}

As for HMAC with SHA-256 in Section 3.1 of {{RFC9053}}, the key size
depends on how the key is obtained. For recipient algorithms that
transport the key (such as SM2-ENC-SM3), the size of the HMAC key
SHOULD be the same as the size of the SM3 output, i.e., 256 bits. For
recipient algorithms that derive the key (such as direct+HKDF-SM3),
the derived key MUST be 256 bits long. Implementations creating and
validating MAC values MUST validate that the key type, key length, and
algorithm are correct and appropriate for the entities involved.

The authentication tag is the full 256-bit HMAC output.

When a COSE key is used with HMAC-SM3, the following
checks are made:

* The "kty" field MUST be present and MUST be "Symmetric".

* If the "alg" field is present, it MUST match the algorithm being
  used.

* If the "key_ops" field is present, it MUST include "MAC create" (9)
  when creating a MAC and "MAC verify" (10) when verifying a MAC.

# Content Encryption Algorithms {#content-encryption}

SM4 {{ISO-SM4}} {{GBT.32907-2016}} is a block cipher with a 128-bit
block size and a 128-bit key. The algorithms in this section use SM4
in place of AES in the authenticated encryption modes already used by
COSE.

## SM4-GCM {#sm4-gcm}

SM4 in Galois/Counter Mode {{GCM}} is used as described for AES-GCM
in Section 4.1 of {{RFC9053}}, with the following parameters:

* The key is 128 bits.

* The nonce is 96 bits. It is carried in the "IV" header parameter,
  or is computed from the "Partial IV" header parameter and the base
  IV of the key, as described in Section 3.1 of {{RFC9052}}.

* The authentication tag is 128 bits. The tag is appended to the
  ciphertext.

| Name | Value | Description |
| :--- | :--- | :--- |
| SM4-GCM | TBD5 | SM4-GCM mode w/ 128-bit key, 128-bit tag |
{: title="SM4-GCM Algorithm Value"}

The same nonce and key combination MUST NOT be used more than once.

These parameters are the same as for the TLS_SM4_GCM_SM3 cipher suite
of {{RFC8998}}, whose test vectors therefore also apply to SM4-GCM.

## SM4-CCM {#sm4-ccm}

SM4 in Counter with CBC-MAC mode {{CCM}} {{RFC3610}} is used as
described for AES-CCM in Section 4.2 of {{RFC9053}}. As with AES-CCM,
two parameters are chosen per algorithm: L, the size in bits of the
length field, which determines the nonce size (15 - L/8 octets), and
M, the size in bits of the authentication tag.

The naming convention "SM4-CCM-L-M-K" follows that of AES-CCM in
{{RFC9053}}, where K is the key size in bits.

| Name | Value | L | M | Nonce Size (octets) |
|:---|:---|:---|:---|:---|
| SM4-CCM-16-64-128 | TBD6 | 16 | 64 | 13 |
| SM4-CCM-16-128-128 | TBD7 | 16 | 128 | 13 |
{: title="SM4-CCM Algorithm Values"}

The nonce is carried in the "IV" header parameter, or is computed from
the "Partial IV" header parameter and the base IV of the key. The
same nonce and key combination MUST NOT be used more than once.

Unlike AES-CCM in {{RFC9053}}, only variants with L = 16 are defined.
With L = 16, the nonce is 13 octets (104 bits) long, and a message is
limited to 2^16 - 1 octets of plaintext. This suits the use cases of
SM4-CCM in COSE, which are constrained environments with short
messages, such as OSCORE {{RFC8613}} and EDHOC {{RFC9528}}; the
AES-CCM variants used there also have L = 16. Variants with L = 64
are not defined for the following reasons:

* Messages of more than 2^16 - 1 octets are not expected in these
  environments. Applications that need to encrypt larger content can
  use SM4-GCM.

* With L = 64, the nonce is only 7 octets (56 bits) long, which is
  too short for nonces to be generated at random.

* No use of these variants is known.

The TLS_SM4_CCM_SM3 cipher suite of {{RFC8998}} uses a 12-byte nonce,
which corresponds to L = 24. That combination is not defined here
either, because COSE AES-CCM does not use it.

## Key Requirements for SM4 AEAD Algorithms

When a COSE key is used with SM4-GCM or SM4-CCM, the following checks
are made:

* The "kty" field MUST be present and MUST be "Symmetric".

* The key MUST be 128 bits long.

* If the "alg" field is present, it MUST match the algorithm being
  used.

* If the "key_ops" field is present, it MUST include "encrypt" (3) or
  "wrap key" (5) when encrypting, and "decrypt" (4) or "unwrap key"
  (6) when decrypting.

# Key Derivation Algorithm {#direct-hkdf-sm3}

This section defines the use of HKDF {{RFC5869}} with HMAC-SM3 as a
direct key derivation algorithm. direct+HKDF-SM3 is used as described
for direct+HKDF-SHA-256 in Section 6.1.2 of {{RFC9053}}, with HMAC-SM3
in place of HMAC-SHA-256.

| Name | Value | Description |
| :--- | :--- | :--- |
| direct+HKDF-SM3 | TBD8 | Shared secret w/ HKDF and SM3 |
{: title="direct+HKDF-SM3 Algorithm Value"}

The "info" input to HKDF is the encoded COSE_KDF_Context structure of
Section 5.2 of {{RFC9053}}. The salt is taken from the "salt" header
parameter if present; otherwise, a string of 32 zero octets is used,
as specified in {{RFC5869}}. The "PartyU" and "PartyV" header
parameters of Section 5.2 of {{RFC9053}} MAY be used.

The key requirements are those of Section 6.1.2 of {{RFC9053}}.

The direct+HKDF-SM3 identifier also identifies HKDF-SM3 where a COSE
algorithm identifier for an HMAC-based HKDF is needed, such as the
HKDF Algorithm of an OSCORE Security Context (Section 3.1 of
{{RFC8613}}; Section 3.2.1 of {{RFC9203}}).

# Content Key Distribution Methods {#key-distribution}

## SM2 Public Key Encryption with SM3 {#sm2-enc-sm3}

This section defines the use of the SM2 public key encryption
algorithm {{GBT.32918.4-2016}} on curveSM2 as a key transport method
(Section 8.5.3 of {{RFC9052}}), in the same way as RSAES-OAEP is used
in COSE. The algorithm is used only in COSE_recipient structures; the
plaintext is the content encryption key (CEK).

| Name | Value | Description |
| :--- | :--- | :--- |
| SM2-ENC-SM3 | TBD9 | SM2 public key encryption using curveSM2 and SM3 |
{: title="SM2 Key Transport Algorithm Value"}

### Encryption

Given the recipient's public key PB on curveSM2 and the CEK of klen
octets, the sender:

1. generates a fresh random integer k in \[1, n-1\];

2. computes C1 = \[k\]G = (x1, y1) and (x2, y2) = \[k\]PB;

3. computes t = KDF(I2OSP(x2, 32) \|\| I2OSP(y2, 32), klen). If t
   consists only of zero octets, it returns to step 1;

4. computes C2 = CEK XOR t;

5. computes C3 = SM3(I2OSP(x2, 32) \|\| CEK \|\| I2OSP(y2, 32)).

KDF is the key derivation function of {{GBT.32918.4-2016}} based on
SM3: KDF(Z, klen) consists of the leftmost klen octets of
SM3(Z \|\| I2OSP(1, 4)) \|\| SM3(Z \|\| I2OSP(2, 4)) \|\| ...

The "ciphertext" field of the COSE_recipient contains

~~~
C1 || C3 || C2
~~~

where C1 is encoded as an uncompressed point {{GBT.32918.1-2016}},
i.e., the octet 0x04
followed by I2OSP(x1, 32) and I2OSP(y1, 32), and C3 is 32 octets.
The ciphertext is thus 97 octets longer than the CEK. The ciphertext
is not ASN.1 DER encoded. The order C1 \|\| C3 \|\| C2 is the one
specified in {{GBT.32918.4-2016}}; the order C1 \|\| C2 \|\| C3 used
by some early implementations MUST NOT be used.

### Decryption

The recipient parses the ciphertext as C1 \|\| C3 \|\| C2, verifies
that C1 is a point on curveSM2 other than the point at infinity,
computes (x2, y2) = \[dB\]C1 with its private key dB, and computes
t = KDF(I2OSP(x2, 32) \|\| I2OSP(y2, 32), klen). It MUST reject the
ciphertext if t consists only of zero octets. It then recovers
CEK = C2 XOR t, recomputes C3, and MUST reject the ciphertext if the
value does not match; this comparison MUST be done in constant time.
Implementations SHOULD NOT report which of these checks failed.

### Header Parameters and Key Requirements

As for all key transport algorithms (Section 8.5.3 of {{RFC9052}}),
the "protected" header of the COSE_recipient MUST be a zero-length
byte string, and the "alg" header parameter is placed in the
unprotected header. The recipient's key is typically identified by
the "kid" header parameter.

When a COSE key is used with SM2-ENC-SM3, the following checks are
made:

* The "kty" field MUST be present and MUST be "EC2".

* The "crv" field MUST be present and MUST be curveSM2.

* If the "alg" field is present, it MUST be SM2-ENC-SM3.

* If the "key_ops" field is present, it MUST include "encrypt" (3)
  when encrypting and "decrypt" (4) when decrypting. As SM2-ENC-SM3 is
  a key transport algorithm, the key wrap values "wrap key" and
  "unwrap key" do not apply.

# JOSE Algorithms {#jose}

This section defines the use of the SM algorithms with JSON Web
Signature (JWS) {{RFC7515}}, JSON Web Encryption (JWE) {{RFC7516}},
and JSON Web Key (JWK) {{RFC7517}}. The cryptographic operations are
those specified in the preceding sections; this section specifies the
JOSE-specific inputs and encodings.

JOSE has no registry for hash algorithms and does not use CCM.
Therefore, no JOSE counterparts are defined for SM3 and SM4-CCM. The
"dir" algorithm of {{RFC7518}} can be used with SM4GCM, so no JOSE
counterpart of direct+HKDF-SM3 is defined.

## curveSM2 in JWK {#jose-curvesm2}

Keys on curveSM2 use the "EC" key type defined in Section 6.2 of
{{RFC7518}}, with the "crv" parameter set to "curveSM2". The "x",
"y", and "d" parameters contain the base64url encoding of the
32-octet values, as specified in Section 6.2 of {{RFC7518}}.

The same curveSM2 key pair SHOULD NOT be used with both SM2-SM3 and
SM2-ENC-SM3. A JWK for curveSM2 SHOULD contain the "alg" parameter to
restrict the key to one algorithm.

## SM2-SM3 for JWS {#jose-sm2-sm3}

The "alg" value "SM2-SM3" denotes the SM2 signature algorithm on
curveSM2 with SM3, as specified in {{sm2-sm3}}, including the fixed
distinguishing identifier of {{sm2-id}}. The message M to be signed
is the JWS Signing Input.

The JWS Signature is the 64-octet string I2OSP(r, 32) \|\| I2OSP(s,
32), as for ECDSA in Section 3.4 of {{RFC7518}}. A verifier MUST
reject a JWS Signature that is not 64 octets long.

When a JWK is used with SM2-SM3, the following checks are made:

* The "kty" parameter MUST be "EC", and the "crv" parameter MUST be
  "curveSM2".

* If the "alg" parameter is present, it MUST be "SM2-SM3".

* If the "use" parameter is present, it MUST be "sig".

* If the "key_ops" parameter is present, it MUST include "sign" when
  signing and "verify" when verifying.

## HS-SM3 for JWS {#jose-hs-sm3}

The "alg" value "HS-SM3" denotes HMAC {{RFC2104}} with SM3. It is
used as HS256 is used in Section 3.2 of {{RFC7518}}, with SM3 in place
of SHA-256: the HMAC is computed over the JWS Signing Input, and the
256-bit HMAC output is the JWS Signature.

As for HS256, a key of 256 bits or larger MUST be used, and the
comparison of the computed HMAC value with the JWS Signature MUST be
done in constant time. The key is represented as a JWK with the "kty"
parameter "oct".

## SM4GCM for JWE {#jose-sm4gcm}

The "enc" value "SM4GCM" denotes SM4 in Galois/Counter Mode {{GCM}}.
It is used as A128GCM is used in Section 5.3 of {{RFC7518}}, with SM4
in place of AES:

* The CEK is 128 bits long.

* The JWE Initialization Vector MUST be 96 bits long.

* The JWE Authentication Tag is 128 bits long.

The Additional Authenticated Data is computed as specified in Section
5.1 of {{RFC7516}}. The parameters are the same as for SM4-GCM in
{{sm4-gcm}}.

## SM2-ENC-SM3 for JWE {#jose-sm2-enc}

The "alg" value "SM2-ENC-SM3" denotes SM2 public key encryption on
curveSM2 with SM3, as specified in {{sm2-enc-sm3}}. It is used for key
encryption, as RSA-OAEP is used in Section 4.3 of {{RFC7518}}: the
CEK is encrypted to the recipient's public key, and the JWE Encrypted
Key is the SM2 ciphertext C1 \|\| C3 \|\| C2 in the format specified
in {{sm2-enc-sm3}}. The recipient performs the decryption and the
checks of {{sm2-enc-sm3}}. Section 11.5 of {{RFC7516}} applies: the
recipient MUST NOT distinguish between format errors, length errors,
and failures of these checks.

When a JWK is used with SM2-ENC-SM3, the following checks are made:

* The "kty" parameter MUST be "EC", and the "crv" parameter MUST be
  "curveSM2".

* If the "alg" parameter is present, it MUST be "SM2-ENC-SM3".

* If the "use" parameter is present, it MUST be "enc".

* If the "key_ops" parameter is present, it MUST include "encrypt" or
  "wrapKey" when encrypting, and "decrypt" or "unwrapKey" when
  decrypting.

# IANA Considerations

IANA is requested to register the values in this section in the
registries of the "CBOR Object Signing and Encryption (COSE)" registry
group {{IANA.COSE}} and of the "JSON Object Signing and Encryption
(JOSE)" registry group {{IANA.JOSE}}.

All requested COSE values are in the "Specification Required" ranges
defined in {{RFC9053}} (see also {{RFC8126}}). The values in
parentheses are suggestions only; the examples in {{examples}} use
them.

RFC Editor: Please replace TBD1 to TBD9 with the values assigned by
IANA and remove this note.

## COSE Elliptic Curves Registry

IANA is requested to register the following value in the "COSE
Elliptic Curves" registry. In the "Reference" column, "Section N"
refers to Section N of this document.

| Name | Value | Key Type | Description | Change Controller | Reference | Recommended |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| curveSM2 | TBD1 (260) | EC2 | SM2 elliptic curve curveSM2 (also known as sm2p256v1) | IETF | {{curvesm2}} | No |
{: title="COSE Elliptic Curves Registration"}

## COSE Algorithms Registry

IANA is requested to register the following values in the "COSE
Algorithms" registry. For all entries, the "Change Controller" column
contains "IETF", and the "Reference" column contains this document
together with the section that defines the algorithm, as listed in
{{algorithms-defined}}. These two columns are omitted from the table
below so that it fits the page width.

| Name | Value | Description | Capabilities | Recommended |
| :--- | :--- | :--- | :--- | :--- |
| SM2-SM3 | TBD2 (-269) | SM2 signature using curveSM2 and SM3 | \[kty\] | No |
| SM3 | TBD3 (-272) | SM3 256-bit Hash | \[\] | No |
| HMAC-SM3 | TBD4 (262) | HMAC w/ SM3 | \[kty\] | No |
| SM4-GCM | TBD5 (256) | SM4-GCM mode w/ 128-bit key, 128-bit tag | \[kty\] | No |
| SM4-CCM-16-64-128 | TBD6 (257) | SM4-CCM mode 128-bit key, 64-bit tag, 13-byte nonce | \[kty\] | No |
| SM4-CCM-16-128-128 | TBD7 (258) | SM4-CCM mode 128-bit key, 128-bit tag, 13-byte nonce | \[kty\] | No |
| direct+HKDF-SM3 | TBD8 (-271) | Shared secret w/ HKDF and SM3 | \[kty\] | No |
| SM2-ENC-SM3 | TBD9 (-270) | SM2 public key encryption using curveSM2 and SM3 | \[kty\] | No |
{: title="COSE Algorithms Registrations"}

## COSE Header Algorithm Parameters Registry

IANA is requested to update the following entries in the "COSE
Header Algorithm Parameters" registry. The "Algorithm" column shows
the algorithm to be added to the existing list of algorithms, and
the "Reference" column shows the reference to be added. The other
columns are unchanged.

| Name | Algorithm | Label | Type | Description | Reference |
| :--- | :--- | :--- | :--- | :--- | :--- |
| salt | direct+HKDF-SM3 | -20 | bstr | Random salt | This document |
| PartyU identity | direct+HKDF-SM3 | -21 | bstr | Party U identity information | This document |
| PartyU nonce | direct+HKDF-SM3 | -22 | bstr / int | Party U provided nonce | This document |
| PartyU other | direct+HKDF-SM3 | -23 | bstr | Party U other provided information | This document |
| PartyV identity | direct+HKDF-SM3 | -24 | bstr | Party V identity information | This document |
| PartyV nonce | direct+HKDF-SM3 | -25 | bstr / int | Party V provided nonce | This document |
| PartyV other | direct+HKDF-SM3 | -26 | bstr | Party V other provided information | This document |
{: title="COSE Header Algorithm Parameters Updates"}

## JSON Web Signature and Encryption Algorithms Registry

IANA is requested to register the following values in the "JSON Web
Signature and Encryption Algorithms" registry. For all entries, the
"JOSE Implementation Requirements" column contains "Optional", the
"Change Controller" column contains "IETF", and the "Reference"
column contains this document together with the section that defines
the algorithm, as listed in {{jose-algorithms-defined}}.

| Algorithm Name | Algorithm Description | Algorithm Usage Location(s) | Algorithm Analysis Document(s) |
| :--- | :--- | :--- | :--- |
| SM2-SM3 | SM2 signature using curveSM2 and SM3 | alg | {{ISO-SM2}}, {{ISO-SM3}} |
| HS-SM3 | HMAC using SM3 | alg | {{ISO-SM3}} |
| SM4GCM | SM4 GCM using 128-bit key | enc | {{ISO-SM4}} |
| SM2-ENC-SM3 | SM2 public key encryption using curveSM2 and SM3 | alg | {{GBT.32918.4-2016}} |
{: title="JSON Web Signature and Encryption Algorithms Registrations"}

## JSON Web Key Elliptic Curve Registry

IANA is requested to register the following value in the "JSON Web
Key Elliptic Curve" registry. In the "Reference" column, "Section N"
refers to Section N of this document.

| Curve Name | Curve Description | JOSE Implementation Requirements | Change Controller | Reference |
| :--- | :--- | :--- | :--- | :--- |
| curveSM2 | SM2 elliptic curve curveSM2 (also known as sm2p256v1) | Optional | IETF | {{jose-curvesm2}} |
{: title="JSON Web Key Elliptic Curve Registration"}

# Security Considerations

The security considerations of {{RFC9052}} and {{RFC9053}} apply to
the COSE algorithms, and those of {{RFC7515}}, {{RFC7516}}, and
{{RFC7518}} apply to the JOSE algorithms. The security considerations
of {{RFC8998}} apply to the use
of the SM algorithms in general.

curveSM2, SM2, and SM3 are designed to provide approximately 128 bits
of security. SM4 uses a 128-bit key.

SM2 signature generation and SM2 encryption require a fresh, secret,
uniformly random value k for each operation, in both COSE and JOSE.
For signatures, reuse or partial disclosure of k reveals the private
key, as with ECDSA. For encryption, reuse of k with the same recipient
key yields the same key stream and reveals the XOR of the encrypted
CEKs, and disclosure of k reveals the CEK. The fixed values of k used
in {{examples}} and {{jose-examples}} are for reproducibility only and
MUST NOT be used in practice. Implementations SHOULD protect the scalar
multiplications against side-channel attacks.

The SM2 signature binds the distinguishing identifier and the public
key through the value Z ({{sm2-id}}). Because this document fixes the
identifier, it provides no additional binding to a signer identity;
applications that need such binding have to include the identity in
the signed content or in protected header parameters.

An SM2 key pair SHOULD be used for a single algorithm only. Using the
same key for both signature and encryption exposes it to
cross-protocol attacks. For this purpose, the COSE and JOSE
algorithms with the same name (SM2-SM3 and SM2-ENC-SM3) are the same
algorithm.

Recipients of SM2-ENC-SM3 ciphertexts MUST validate that the
received point C1 is on curveSM2 and is not the point at infinity, to prevent invalid-curve attacks.
SM2 decryption failures SHOULD be indistinguishable to an attacker.

SM4 has a 128-bit block size. As with AES, the amount of data
processed with a single key has to be limited. The limits that
{{I-D.irtf-cfrg-aead-limits}} gives for AES-GCM and AES-CCM apply to
SM4-GCM and SM4-CCM. Nonces MUST NOT be reused with the same key in
any of the SM4 modes defined in this document; for SM4-GCM, reuse of
a nonce destroys both confidentiality and integrity.

Truncated authentication tags (SM4-CCM with M = 64) offer a lower
forgery resistance and SHOULD be used only in
constrained environments where the additional overhead of full tags
is unacceptable.

To avoid cross-protocol concerns, implementations MUST NOT use the
same key with more than one of the SM4 modes.

The HMAC values of HMAC-SM3 and HS-SM3 MUST be compared in constant
time, as required for HS256 in Section 3.2 of {{RFC7518}}.

--- back

# COSE Examples {#examples}

This appendix gives examples of COSE objects using the algorithms of
this document. The examples are shown in CBOR diagnostic notation
followed by the hexadecimal encoding. They use the values suggested to
IANA; they will be regenerated if IANA assigns different values.

All examples use the payload "This is the content." (20 octets) and an
empty external_aad. The random values were fixed so that the
examples can be reproduced; the value of k used for each SM2
operation is given with the example.

The examples were generated with an implementation independent of
OpenSSL, except for SM3. The SM2 signature, SM2 decryption, and
HMAC-SM3 results were cross-checked with OpenSSL 4.1. The
SM4-GCM and SM4-CCM implementations reproduce the test vectors in
Appendix A of {{RFC8998}}.

## Keys {#ex-keys}

The SM2 signing key:

~~~ cbor-diag
{::include examples/key-sm2-sign.diag}
~~~

The SM2 encryption key:

~~~ cbor-diag
{::include examples/key-sm2-enc.diag}
~~~

The symmetric keys used for SM4-GCM, SM4-CCM-16-64-128, and
SM4-CCM-16-128-128, one key per algorithm:

~~~ cbor-diag
{::include examples/key-sm4-gcm.diag}
~~~

~~~ cbor-diag
{::include examples/key-sm4-ccm-16-64-128.diag}
~~~

~~~ cbor-diag
{::include examples/key-sm4-ccm-16-128-128.diag}
~~~

The symmetric key used for HMAC-SM3 and direct+HKDF-SM3:

~~~ cbor-diag
{::include examples/key-sym-mac.diag}
~~~

## SM2-SM3 Signature {#ex-sm2-sm3-signature}

The encoded Sig_structure (ToBeSigned):

~~~
{::include examples/sign1-sm2.tbs}
~~~

The value of k used for the signature:

~~~
{::include examples/sign1-sm2.k}
~~~

The COSE_Sign1 object:

~~~ cbor-diag
{::include examples/sign1-sm2.diag}
~~~

~~~
{::include examples/sign1-sm2.hex}
~~~

## HMAC-SM3 {#ex-hmac-sm3}

The encoded MAC_structure:

~~~
{::include examples/mac0-hmac-sm3.tbm}
~~~

The COSE_Mac0 object:

~~~ cbor-diag
{::include examples/mac0-hmac-sm3.diag}
~~~

~~~
{::include examples/mac0-hmac-sm3.hex}
~~~

## SM4-GCM {#ex-sm4-gcm}

The encoded Enc_structure:

~~~
{::include examples/encrypt0-sm4-gcm.aad}
~~~

The COSE_Encrypt0 object:

~~~ cbor-diag
{::include examples/encrypt0-sm4-gcm.diag}
~~~

~~~
{::include examples/encrypt0-sm4-gcm.hex}
~~~

## SM4-CCM-16-64-128 {#ex-sm4-ccm-16-64-128}

~~~ cbor-diag
{::include examples/encrypt0-sm4-ccm-16-64-128.diag}
~~~

~~~
{::include examples/encrypt0-sm4-ccm-16-64-128.hex}
~~~

## SM4-CCM-16-128-128 {#ex-sm4-ccm-16-128-128}

~~~ cbor-diag
{::include examples/encrypt0-sm4-ccm-16-128-128.diag}
~~~

~~~
{::include examples/encrypt0-sm4-ccm-16-128-128.hex}
~~~

## SM2-ENC-SM3 with SM4-GCM {#ex-sm2-enc-sm3-with-sm4-gcm}

The CEK:

~~~
{::include examples/encrypt-sm2-enc.cek}
~~~

The value of k used for the SM2 encryption of the CEK:

~~~
{::include examples/encrypt-sm2-enc.k}
~~~

The COSE_Encrypt object. The CEK is encrypted for the SM2 encryption
key shown above:

~~~ cbor-diag
{::include examples/encrypt-sm2-enc.diag}
~~~

~~~
{::include examples/encrypt-sm2-enc.hex}
~~~

## direct+HKDF-SM3 with SM4-GCM {#ex-direct-hkdf-sm3-with-sm4-gcm}

The encoded COSE_KDF_Context:

~~~
{::include examples/encrypt-direct-hkdf-sm3.context}
~~~

The derived CEK:

~~~
{::include examples/encrypt-direct-hkdf-sm3.cek}
~~~

The COSE_Encrypt object:

~~~ cbor-diag
{::include examples/encrypt-direct-hkdf-sm3.diag}
~~~

~~~
{::include examples/encrypt-direct-hkdf-sm3.hex}
~~~

## SM3 Hash {#ex-sm3-hash}

The SM3 hash of the payload, as a COSE_CertHash {{RFC9360}} array
\[hashAlg, hashValue\]:

~~~ cbor-diag
{::include examples/hash-sm3}
~~~

# JOSE Examples {#jose-examples}

This appendix gives examples of JOSE objects using the algorithms of
this document. All examples use the payload "This is the content."
(20 octets) and the JWS and JWE Compact Serializations. Line breaks
within the serializations are for display purposes only. As in
{{examples}}, the random values were fixed so that the examples can be
reproduced; each SM2 operation uses a different k, which is given with
the example.

The SM2-SM3 signature, SM2 decryption, and HS-SM3 results were
cross-checked with OpenSSL 4.1.

## Keys {#jex-keys}

The SM2 signing key (the same key pair as in {{ex-keys}}):

~~~ json
{::include examples/jwk-sm2-sign.json}
~~~

The SM2 encryption key (the same key pair as in {{ex-keys}}):

~~~ json
{::include examples/jwk-sm2-enc.json}
~~~

The symmetric key used for HS-SM3:

~~~ json
{::include examples/jwk-oct-mac.json}
~~~

## SM2-SM3 {#jex-sm2-sm3}

The JWS Protected Header:

~~~ json
{::include examples/jws-sm2-sm3.header}
~~~

The value of k used for the signature:

~~~
{::include examples/jws-sm2-sm3.k}
~~~

The JWS:

~~~
{::include examples/jws-sm2-sm3.jws}
~~~

## HS-SM3 {#jex-hs-sm3}

The JWS Protected Header:

~~~ json
{::include examples/jws-hs-sm3.header}
~~~

The JWS:

~~~
{::include examples/jws-hs-sm3.jws}
~~~

## SM2-ENC-SM3 with SM4GCM {#jex-sm2-enc}

The JWE Protected Header:

~~~ json
{::include examples/jwe-sm2-enc.header}
~~~

The CEK:

~~~
{::include examples/jwe-sm2-enc.cek}
~~~

The value of k used for the SM2 encryption of the CEK:

~~~
{::include examples/jwe-sm2-enc.k}
~~~

The JWE:

~~~
{::include examples/jwe-sm2-enc.jwe}
~~~

# Acknowledgments
{:numbered="false"}

TODO
