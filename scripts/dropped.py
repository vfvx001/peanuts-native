#!/usr/bin/env python3
"""Banana Native paths Peanuts Native does not carry (the Switch 2 profiles, games/04*, and their host gates), listed in DROPPED below.

Notes and docs that came from Banana Native may still link to them; the doc checks that would otherwise fail on such a link (packer/tests/test_docs.py,
tools/docs_gallery.py) excuse a target this module calls dropped. Each pattern is a shell `case` pattern on the repo-relative path, where `*` also
matches `/` (fnmatchcase reads it the same way).
  dropped.py <path>...   prints each path that is dropped; exit 0 when all are, 1 otherwise
"""
from fnmatch import fnmatchcase
from pathlib import Path
import sys

REPO = Path(__file__).resolve().parents[1]
DROPPED = (   # (pattern, reason)
    ('games/04*', 'Switch 2 game profiles (title IDs 04...): Peanuts Native supports Switch 1 games only (owner, 2026-11-26)'),
    ('engine/host/android/dkb_wide.c', 'Donkey Kong Bananza (Switch 2) aspect gates, OBS_DKB_WIDE'),
    ('engine/host/android/mkw_wide.c', 'Mario Kart World (Switch 2) aspect gates, OBS_MKW_WIDE'),
    ('engine/host/android/mtf_size.c', 'Mario Tennis Fever (Switch 2) scene size gate, OBS_MTF_SIZE'),
    ('engine/host/tests/t_dkb_wide.c', 'test of dkb_wide.c'),
    ('engine/host/tests/t_mkw_wide.c', 'test of mkw_wide.c'),
    ('engine/host/tests/t_mtf_size.c', 'test of mtf_size.c'),
)


KEPT = ('games/0400A3A01EE4C000/*',   # Pokopia (Switch 2) restored by the owner, 2026-12-06
        'games/0400486024DEC000/*')   # Ocarina of Time (Switch 2) restored by the owner, 2026-12-18


def patterns():
    return [pat for pat, _ in DROPPED]


def dropped(path):
    """whether a path (repo-relative, or absolute inside the repo) is one Peanuts Native does not carry"""
    p = Path(path)
    if p.is_absolute():
        try: p = p.resolve().relative_to(REPO)
        except ValueError: return False
    s = p.as_posix()
    if any(fnmatchcase(s, pat) for pat in KEPT): return False
    return any(fnmatchcase(s, pat) for pat in patterns())


def dropped_title(tid):
    """whether a title ID's profile folder (games/<tid>) is dropped"""
    return dropped(f'games/{tid}/game.tsv')


if __name__ == '__main__':
    hits = [a for a in sys.argv[1:] if dropped(a)]
    print('\n'.join(hits))
    sys.exit(0 if sys.argv[1:] and len(hits) == len(sys.argv[1:]) else 1)
