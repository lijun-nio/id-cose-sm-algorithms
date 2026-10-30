#!/bin/sh
# Cross-check the generated examples against OpenSSL (3.x or later).
# Usage: check.sh EXAMPLES_DIR
set -e
DIR=${1:-examples}
. "$DIR/vectors.env"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT

# Compares an actual and an expected hex value.
expect() {
  if [ "$2" = "$3" ]; then echo "$1 OK"; else echo "$1 FAILED"; exit 1; fi
}

# Builds an SM2 private key PEM from a raw hex scalar.
mkkey() {
  cat > "$T/k.cnf" <<CNF
asn1=SEQUENCE:k
[k]
v=INTEGER:1
d=FORMAT:HEX,OCTETSTRING:$1
p=EXPLICIT:0,OID:1.2.156.10197.1.301
CNF
  openssl asn1parse -genconf "$T/k.cnf" -out "$T/k.der" > /dev/null
  openssl pkey -inform DER -in "$T/k.der" -out "$2"
}

hex2bin() { printf '%s' "$1" | xxd -r -p > "$2"; }
bin2hex() { xxd -p | tr -d '\n'; }

# DER-encodes a positive integer given as hex (helper for SM2 structures).
derint() {
  v=$(printf '%s' "$1" | sed 's/^\(00\)*//')
  case $v in [89a-f]*) v=00$v;; esac
  printf '02%02x%s' $((${#v} / 2)) "$v"
}
derlen() { n=$1; if [ $n -lt 128 ]; then printf '%02x' $n; else printf '81%02x' $n; fi; }

# Verifies an SM2 signature r||s (hex) over a message (hex) with the default ID.
sm2verify() {
  hex2bin "$3" "$T/msg"
  r=$(printf '%s' "$4" | cut -c1-64); s=$(printf '%s' "$4" | cut -c65-128)
  body="$(derint "$r")$(derint "$s")"
  hex2bin "30$(derlen $((${#body} / 2)))$body" "$T/sig.der"
  if openssl pkeyutl -verify -inkey "$2" -rawin -in "$T/msg" -digest sm3 \
      -pkeyopt distid:1234567812345678 -sigfile "$T/sig.der" > /dev/null; then
    echo "$1 OK"
  else
    echo "$1 FAILED"; exit 1
  fi
}

# Decrypts an SM2 ciphertext C1||C3||C2 (hex) by converting it to the
# GM/T 0009 DER form.
sm2decrypt() {
  x=$(printf '%s' "$2" | cut -c3-66); y=$(printf '%s' "$2" | cut -c67-130)
  c3=$(printf '%s' "$2" | cut -c131-194); c2=$(printf '%s' "$2" | cut -c195-)
  body="$(derint "$x")$(derint "$y")0420${c3}04$(derlen $((${#c2} / 2)))$c2"
  hex2bin "30$(derlen $((${#body} / 2)))$body" "$T/ct.der"
  openssl pkeyutl -decrypt -inkey "$1" -in "$T/ct.der" | bin2hex
}

hmacsm3() { openssl mac -digest SM3 -macopt hexkey:$1 -in "$2" HMAC | tr 'A-F' 'a-f'; }

mkkey "$SIGN_D" "$T/sign.pem"
mkkey "$ENC_D" "$T/enc.pem"

# COSE
sm2verify "COSE SM2-SM3" "$T/sign.pem" "$SIGN_TBS" "$SIGN_SIG"
expect "COSE SM2-ENC-SM3" "$(sm2decrypt "$T/enc.pem" "$ENC_WRAPPED")" "$ENC_CEK"

K=849b57219dae48de646d07dbb533566e; IV=89f52f65a1c580933b5261a76c9e5b1a
got=$(printf 'This is the content.' | openssl enc -sm4-ctr -K $K -iv $IV | bin2hex)
expect "COSE SM4-CTR" "$got" "$CTR_CT"
got=$(printf 'This is the content.' | openssl enc -sm4-cbc -K $K -iv $IV | bin2hex)
expect "COSE SM4-CBC" "$got" "$CBC_CT"

MK=849b57219dae48de646d07dbb533566e976686457c1491be3a76dcea6c427188
hex2bin "$MAC_TBM_32" "$T/tbm"
expect "COSE HMAC-SM3" "$(hmacsm3 $MK "$T/tbm")" "$MAC_TAG_32"

# JOSE
sm2verify "JWS SM2-SM3" "$T/sign.pem" "$JWS_SI" "$JWS_SIG"
hex2bin "$JWS_HS_SI" "$T/si"
expect "JWS HS-SM3" "$(hmacsm3 $MK "$T/si")" "$JWS_HS_TAG"
expect "JWE SM2-ENC" "$(sm2decrypt "$T/enc.pem" "$JWE_WRAPPED")" "$JWE_CEK"
