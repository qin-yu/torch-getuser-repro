# Overwrite the installed torch files with the patched copies in ./fixed.
import pathlib
import shutil
import sysconfig

src = pathlib.Path(__file__).parent / "fixed"
dst = pathlib.Path(sysconfig.get_paths()["purelib"])
for f in sorted(src.rglob("*.py")):
    target = dst / f.relative_to(src)
    assert target.exists(), target
    shutil.copyfile(f, target)
    print("patched", target)
