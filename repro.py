import os
import sys

import torch
from torch._inductor.runtime.cache_dir_utils import default_cache_dir

print(f"python {sys.version.split()[0]} / torch {torch.__version__} / {sys.platform}")
print({k: os.environ.get(k) for k in ("LOGNAME", "USER", "LNAME", "USERNAME")})
print("inductor default_cache_dir():", default_cache_dir())


class M(torch.nn.Module):
    def forward(self, x):
        return x + 1


torch.export.draft_export(M(), (torch.randn(3),))
print("draft_export OK")
