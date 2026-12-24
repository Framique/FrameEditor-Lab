"""Keeps the app's code locked in this public repository. Needs the password LAB_PASSWORD."""
import hashlib, io, os, subprocess, sys, tarfile
from cryptography.fernet import Fernet, InvalidToken

SKIP = {".git", "out", "__pycache__", ".DS_Store", ".from"}


def box():
    try:
        return Fernet(os.environ.get("LAB_PASSWORD", "").strip().encode())
    except ValueError:
        sys.exit("The secret LAB_PASSWORD is missing or wrong. Add it in the settings of this repository.")


def lock(folder, out):
    pack = io.BytesIO()
    with tarfile.open(fileobj=pack, mode="w:xz") as t:
        for name in sorted(os.listdir(folder)):
            t.add(os.path.join(folder, name), name, filter=lambda i: None if os.path.basename(i.name) in SKIP else i)
    with open(out, "wb") as f:
        f.write(box().encrypt(pack.getvalue()))


def unlock(locked, folder):
    with open(locked, "rb") as f:
        try:
            pack = box().decrypt(f.read())
        except InvalidToken:
            sys.exit("The password doesn't fit, or the locked code was changed.")
    with tarfile.open(fileobj=io.BytesIO(pack), mode="r:xz") as t:
        t.extractall(folder, filter="data")
    with open(locked, "rb") as f, open(os.path.join(folder, ".from"), "w") as out:  # which version this is, for send.sh
        data = f.read()
        out.write(hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest())


def run(log, folder, *command):
    """Runs a step without showing its text here, because logs of a public repository are public and could show code."""
    safe, env = box(), {k: v for k, v in os.environ.items() if k != "LAB_PASSWORD"}
    # The step must not see the small Python environment that this program runs in, or it would build with that one.
    here = os.path.normcase(os.path.realpath(sys.prefix))
    env["PATH"] = os.pathsep.join(d for d in env["PATH"].split(os.pathsep) if d and not os.path.normcase(os.path.realpath(d)).startswith(here))
    for k in ("VIRTUAL_ENV", "PYTHONHOME", "PYTHONPATH", "UV_PYTHON", "UV_RUN_RECURSION_DEPTH", "__PYVENV_LAUNCHER__"):
        env.pop(k, None)
    p = subprocess.run(command, cwd=folder, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    os.makedirs("logs", exist_ok=True)
    with open("logs/" + log + ".locked", "wb") as f:
        f.write(safe.encrypt(p.stdout))
    print(log, "passed" if p.returncode == 0 else "FAILED")
    sys.exit(1 if p.returncode else 0)


def show(log):
    with open(log, "rb") as f:
        sys.stdout.buffer.write(box().decrypt(f.read()))


{"lock": lock, "open": unlock, "run": run, "show": show}[sys.argv[1]](*sys.argv[2:])
