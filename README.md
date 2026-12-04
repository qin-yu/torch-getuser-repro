# `torch.export.draft_export()` crashes when `getpass.getuser()` fails

`torch.export.draft_export()` calls `getpass.getuser()` without a fallback
(`CaptureStructuredTrace` in `torch/export/_draft_export.py`), so it raises when no
username can be determined:

| Environment | Python <= 3.12 | Python >= 3.13 |
|---|---|---|
| Windows + tox with default settings (tox 4 does not pass `USERNAME` through) | `ModuleNotFoundError: No module named 'pwd'` | `OSError` |
| Linux container running as a uid with no `/etc/passwd` entry | `KeyError` | `OSError` |

The Inductor cache dir had the same problem and was fixed in pytorch/pytorch#184208
(shipped in torch 2.13); `repro.py` prints `default_cache_dir()` to show that part works.

Jobs (`.github/workflows/repro.yml`):

- `release`: torch 2.13.0, expected to fail in `draft_export`.
- `fixed`: torch nightly 2.17.0.dev20261203 with the proposed patch (`fixed/`, copied over
  the installed files by `apply_fix.py`), expected to pass.

Prepared with the help of an AI assistant (Claude).
