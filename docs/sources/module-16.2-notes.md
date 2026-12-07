# Module 16.2 Password cracking fundamentals — original study notes

Source: OffSec PEN-200 portal, paraphrased for private gap analysis. Not OffSec verbatim republication.
URL: https://portal.offsec.com/courses/pen-200-44065/learning/password-attacks-44959/password-attacks-45022
Captured: 2026-12-07

## LU objectives
Understand password cracking fundamentals; mutate wordlists; explain basic cracking methodology; attack password-manager key files; attack SSH private key passphrases.

## 16.2.1 Encryption, hashes, and cracking
- Encryption two-way: symmetric (AES) vs asymmetric (RSA). Hash/digest one-way fixed-length (SHA1, MD5, SHA-256). Login compares hashes; offline crack = re-hash candidates; no network, no lockout.
- Example: `echo -n "secret" | sha256sum` (must use -n). Target hash for secret1 shown in lab.
- Tools: John (CPU-first); Hashcat (GPU-first, OpenCL/CUDA; can run CPU). Slow hashes (bcrypt) may favor CPU. Time = keyspace / rate. Keyspace = charset^length. Length beats complexity exponentially.
- Commands: `hashcat -b` benchmark; `python3 -c "print(62**5)"` etc. Modes: MD5 0, SHA1 100, SHA2-256 1400.

## 16.2.2 Mutating wordlists
- Rule-based attacks: `$X` append, `^X` prepend, `c` capitalize-first. Same-line rules apply L→R; separate lines = independent rules.
- `hashcat -r rule --stdout wordlist` debug. Prebuilt rules in `/usr/share/hashcat/rules/` (best66, dive, rockyou-30000, leetspeak, …). Known policy > blind rules.
- RAM warning: allocate more VM RAM if "Not enough allocatable device memory".

## 16.2.3 Cracking methodology
Five steps: (1) extract hashes (2) identify/reformat with hashid/hash-identifier (3) estimate time vs engagement window (4) prepare wordlist+rules+policy/leaks (5) attack with exact copy of hashes. Caution: hashid may not distinguish MD2/MD4/MD5.

## 16.2.4 Password manager (KeePass)
- Lab SALESWK01 192.168.50.203 jason. Find KeePass; `Get-ChildItem -Path C:\ -Include *.kdbx -File -Recurse -ErrorAction SilentlyContinue`.
- `keepass2john Database.kdbx > keepass.hash`; strip `Database:` prefix. Hashcat `-m 13400`. Crack with rockyou + rockyou-30000.rule.

## 16.2.5 SSH private key passphrase
- Stolen private key is useless until passphrase is cracked.
- `chmod 600`; try `ssh -i …` first. Plaintext notes beside the key may fail as the passphrase but remain useful for spraying elsewhere / building custom rules.
- `ssh2john id_rsa > ssh.hash`; strip filename: prefix. `$6$` marker ≈ SHA-512-style OpenSSH private-key hash for John.
- Hashcat modes for SSH private keys (e.g. `22921`). Modern keys with `aes-256-ctr` often fail Hashcat with "Token length exception / No hashes loaded" → fall back to John.
- Build custom rules from user notes/patterns (capitalization, digit habits like 137, left-keyboard specials). Example lab crack: `Umbrella137!`.
- John: add `[List.Rules:name]` block to `john.conf` (append carefully), then `john --wordlist=… --rules=name ssh.hash`; show with `--show`.
- After crack: `ssh -i id_rsa -p 2222 dave@host` with the passphrase works.
