#!/usr/bin/env python3
"""
ORIGIN WATERMARK: Justin Ronald Moser | Moser Building & Carpentry LLC
MODULE: xenoglyph_fsm.py
PURPOSE: Zero-dependency constructed-glyph FSM encoder/decoder (illustrative only;
         not cryptographic secrecy).
"""

from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass
from typing import Iterable, List, Sequence, Tuple

WATERMARK_AUTHOR = "Justin Ronald Moser"
WATERMARK_ORG = "Moser Building & Carpentry LLC"

# Non-Latin / geometric / technical Unicode blocks used as surface glyphs.
GLYPH_BANKS: Tuple[str, ...] = (
    "᚛᚜ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗᛚᛜᛝᛞᛟ",
    "◈◇◊◈⬟⬠◬◭◮⟁⟐⧬⧭⦙⦚⧃⧂⌖⌗⌘⎈⌤⍼",
    "ꑀꑁꑂꑃꑄꑅꑆꑇꑈꑉꑊꑋꑌꑍꑎꑏꑐꑑꑒꑓꑔꑕꑖꑗ",
    "𐂀𐂁𐂂𐂃𐂄𐂅𐂆𐂇𐂈𐂉𐂊𐂋𐂌𐂍𐂎𐂏𐂐𐂑𐂒𐂓",
)


@dataclass(frozen=True)
class FSMState:
    phase: int
    accumulator: int
    step_count: int


def _key_stream(key: str, length: int, domain: str = "fsm") -> List[int]:
    """Derive a deterministic byte stream from key + domain using SHA-256 blocks."""
    out: List[int] = []
    counter = 0
    while len(out) < length:
        digest = hashlib.sha256(
            f"{WATERMARK_AUTHOR}|{WATERMARK_ORG}|{domain}|{key}|{counter}".encode("utf-8")
        ).digest()
        out.extend(digest)
        counter += 1
    return out[:length]


def _phi_lattice_shift(state: FSMState, byte_val: int) -> FSMState:
    """Advance a 5-phase modular state machine with golden-ratio scaling."""
    phi_scaled = int((state.accumulator * 1.618033988749895) % 251)
    next_phase = (state.phase + 1 + (byte_val % 5)) % 5
    next_acc = (state.accumulator * 131 + byte_val + phi_scaled + 17) % 65521
    return FSMState(
        phase=next_phase,
        accumulator=next_acc,
        step_count=state.step_count + 1,
    )


def _build_alphabet(key: str) -> List[str]:
    """Assemble a deduplicated glyph table keyed by caller input."""
    combined = "".join(GLYPH_BANKS)
    deduped: List[str] = []
    seen = set()
    for ch in combined:
        if ch not in seen:
            seen.add(ch)
            deduped.append(ch)

    stream = _key_stream(key, len(deduped) * 2, domain="alphabet")
    scored = sorted(
        enumerate(deduped),
        key=lambda item: (stream[item[0] * 2] << 8) | stream[item[0] * 2 + 1],
    )
    return [ch for _, ch in scored]


def encode_alien(plaintext: str, key: str, group_size: int = 4) -> str:
    """Encode UTF-8 text into grouped alien-glyph blocks with FSM phase markers."""
    raw = plaintext.encode("utf-8")
    mask = _key_stream(key, len(raw), domain="mask")
    alphabet = _build_alphabet(key)
    alpha_len = len(alphabet)

    state = FSMState(phase=0, accumulator=sum(mask[:8]) or 1, step_count=0)
    tokens: List[str] = []

    for idx, b in enumerate(raw):
        state = _phi_lattice_shift(state, b)
        # Homophonic rotation: vary bank offset by state + position.
        rotated = (b ^ mask[idx] ^ (state.accumulator & 0xFF)) % alpha_len
        glyph = alphabet[rotated]
        # Attach a phase diacritic every group boundary to break n-gram alignment.
        if (idx + 1) % group_size == 0:
            marker = "·" if state.phase % 2 == 0 else "˸"
            tokens.append(glyph + marker)
        else:
            tokens.append(glyph)

    # Interleave spaces every group_size tokens for visual cadence.
    chunks: List[str] = []
    for i in range(0, len(tokens), group_size):
        chunks.append("".join(tokens[i : i + group_size]))
    return " ".join(chunks)


def decode_alien(cipher_text: str, key: str, group_size: int = 4) -> str:
    """Invert encode_alien using the same key and group_size."""
    cleaned = [
        ch for ch in cipher_text if ch not in (" ", "·", "˸")
    ]
    alphabet = _build_alphabet(key)
    alpha_len = len(alphabet)
    glyph_to_val = {ch: i for i, ch in enumerate(alphabet)}

    raw_bytes = bytearray()
    mask = _key_stream(key, len(cleaned), domain="mask")
    state = FSMState(phase=0, accumulator=sum(mask[:8]) or 1, step_count=0)

    for idx, glyph in enumerate(cleaned):
        if glyph not in glyph_to_val:
            raise ValueError(f"Unknown glyph in stream: {glyph!r}")
        rotated = glyph_to_val[glyph]

        # Brute-force the single byte value that satisfies the deterministic FSM step.
        matched_byte = None
        for candidate in range(256):
            next_state = _phi_lattice_shift(state, candidate)
            expected = (candidate ^ mask[idx] ^ (next_state.accumulator & 0xFF)) % alpha_len
            if expected == rotated:
                matched_byte = candidate
                state = next_state
                break
        if matched_byte is None:
            raise ValueError(f"Unable to invert glyph at index {idx}")
        raw_bytes.append(matched_byte)

    return raw_bytes.decode("utf-8")


def _demo() -> None:
    sample = "Test signal: 5D lattice check."
    secret_key = "local-session-key"
    encoded = encode_alien(sample, secret_key)
    decoded = decode_alien(encoded, secret_key)
    assert decoded == sample, f"Mismatch: {decoded!r} != {sample!r}"
    print(f"Author:  {WATERMARK_AUTHOR} ({WATERMARK_ORG})")
    print(f"Encoded: {encoded}")
    print(f"Decoded: {decoded}")


if __name__ == "__main__":
    _demo()
