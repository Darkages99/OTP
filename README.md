# OTP

> **Status: not finished.** This is a work in progress. Encrypting and then
> decrypting a message does not yet give back the original text, so don't use
> it for anything real.

A one-time-pad cipher in Python. Text is first turned into two-digit codes
with a small codebook (single letters plus common pairs such as `TH`, `ER` and
`ION`, punctuation and a space code), then combined with a random key of the
same length.

## Files

- `OPT ENCRYPTION SOFTWARE.py` generates a key, saves it to `key.txt` and
  encrypts a message.
- `OTP DECRYPT.py` reads `key.txt` and decrypts.

## Still to do

- Make encrypt → decrypt round-trip correctly.
- Never reuse a key (a one-time pad is only secure if each key is used once).
