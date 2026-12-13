"""Run the complete menu suite in Linux or WSL, with isolated generated data."""
import concurrent.futures as pool
import hashlib
import os
from pathlib import Path
import shutil
import subprocess as sp
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
DB = "https://raw.githubusercontent.com/ACDevkit/vicehook/c9d87a9304041b1ea5def388d9428e64d7a68834/data/natives-1794606036.json"
DIGEST = "4cf36d398780c4bc669eb61cebbcdf2d92eb7c75423119fa1d4561264198f4f7"


def main(tmp):
    for folder in ["src", "tests/sim", "sdk", "include", "data"]:
        shutil.copytree(ROOT / folder, tmp / folder,
                        ignore=shutil.ignore_patterns("run", "run_*", "*.o", "sim.exe", "*.log"))
    os.chdir(tmp / "tests/sim")
    local = os.getenv("VICEHOOK_DB")
    data = Path(local).read_bytes() if local else urllib.request.urlopen(DB, timeout=45).read()
    if hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest() != DIGEST:
        raise ValueError("ViceHook database checksum mismatch")
    Path("db.json").write_bytes(data)
    sp.run(["python3", "gen_native_db.py", "db.json"], check=True)
    code = Path("sim.cpp").read_text()
    for collection, fixture in [("vehicles", "veh_names.txt"), ("peds", "kits.txt")]:
        rows = (tmp / "data" / (collection + ".txt")).read_text(encoding="utf-8-sig").splitlines()
        Path(fixture).write_text("".join(r.split("|")[1] + "\n" for r in rows if "|" in r and not r.startswith("#")))
        code = code.replace("/tmp/" + fixture, fixture)
    Path("sim.cpp").write_text(code)

    def compile_unit(path):
        obj = (path.parent.name or "sim") + "-" + path.stem + ".o"
        sp.run(["g++", "-std=c++17", "-O1", "-w", "-Ishim", "-I../../sdk/vicehook/inc",
                "-I../../src", "-c", str(path), "-o", obj], check=True)
        return obj

    with pool.ThreadPoolExecutor(min(os.cpu_count() or 2, 6)) as workers:
        objects = list(workers.map(compile_unit, [*Path(".").glob("*.cpp"), *Path("../../src").glob("*.cpp")]))
    sp.run(["g++", *objects, "-o", "sim"], check=True)
    # Use upstream's session ordering, including stateful restart tests.
    runner = (ROOT / "tests/sim/run_sim.sh").read_text()
    sessions = runner[runner.index("rm -rf run &&"):]
    sp.run(["bash", "-ec", sessions], check=True)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        main(Path(directory))
