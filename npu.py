"""Developer's Python/torchrun command in the Ascend backend. No acceptance decisions."""
import argparse
import fcntl
import json
import os
import re
import secrets
import signal
import stat
import subprocess
import sys
import time
from contextlib import ExitStack, contextmanager
from pathlib import Path


def save(path, data):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    temp.replace(path)


def client():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--baseline", action="store_true")
    cli.add_argument("--ranks", type=int, choices=[0, 1, 2, 4, 8], default=8)
    cli.add_argument("--timeout", type=int, default=1800)
    cli.add_argument("script", help="filename inside acceptance/scripts/")
    cli.add_argument("args", nargs=argparse.REMAINDER)
    args = cli.parse_args()
    key = secrets.token_hex(10)
    save(Path("/work/channel") / (key + ".json"), vars(args))
    job = Path("/work/jobs") / key
    print(f"Job {job}, see run.log and output/", flush=True)
    while not (job / "status.json").is_file():
        time.sleep(1)
    result = json.loads((job / "status.json").read_text())
    print(result, flush=True)
    if (job / "run.log").is_file():
        with (job / "run.log").open("rb") as log:
            log.seek(max(0, log.seek(0, 2) - 4000))
            print(log.read().decode(errors="replace"))
    return result["exit"]


def settings():
    ids = os.environ["ASCEND_RT_VISIBLE_DEVICES"].split(",")
    if len(ids) != 8 or len(set(ids)) != 8 or not all(re.fullmatch(r"0|[1-9][0-9]*", x) for x in ids):
        raise ValueError("Expected eight distinct allocated devices")
    return ids


def board_ids(ids, mapping):
    """Resolve the actual boards. Never infer a fixed chip count per board."""
    result = {}
    for row in mapping.splitlines():
        fields = row.split()
        # npu-smi info -m: NPU ID, chip ID, logic ID, physical ID, name.
        if len(fields) < 4 or not all(x.isdecimal() for x in fields[:4]):
            continue  # Includes non-compute MCU rows.
        board, _, logical, physical = fields[:4]
        if logical not in ids:
            continue
        if logical in result or logical != physical:
            raise ValueError("Ambiguous or remapped Ascend device IDs")
        result[logical] = int(board)
    if set(result) != set(ids):
        raise ValueError("npu-smi info -m does not cover the allocated devices")
    return [result[i] for i in ids]


@contextmanager
def lease(ids, wait):
    deadline = time.monotonic() + wait
    mapping = subprocess.check_output(["npu-smi", "info", "-m"], text=True, timeout=30)
    boards = set(board_ids(ids, mapping))
    while True:
        with ExitStack() as locks:
            try:
                for i in sorted(map(int, ids)):
                    fd = os.open(f"/tmp/graph-rsi-die-{i}.lock", os.O_WRONLY | os.O_CREAT |
                                 os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
                    locks.callback(os.close, fd)
                    if not stat.S_ISREG(os.fstat(fd).st_mode):
                        raise ValueError("Unsafe device lock")
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                state = subprocess.check_output(["npu-smi", "info"], text=True, timeout=30)
                idle = all(re.search(rf"No running processes found in NPU\s+{b}\b", state)
                           for b in boards)
            except BlockingIOError:
                idle = False
            if idle:
                yield
                return
        if time.monotonic() >= deadline:
            raise TimeoutError("Allocated devices are busy")
        time.sleep(15)


def request(path):
    fd = os.open(path, os.O_NOFOLLOW | os.O_NONBLOCK | os.O_RDONLY)
    with os.fdopen(fd, "rb") as f:
        if not stat.S_ISREG(os.fstat(fd).st_mode) or os.fstat(fd).st_size > 65536:
            raise ValueError("Invalid request file")
        data = json.load(f)
    if (not isinstance(data, dict) or set(data) != {"baseline", "ranks", "script", "timeout", "args"}
            or type(data["baseline"]) is not bool or type(data["ranks"]) is not int
            or data["ranks"] not in (0, 1, 2, 4, 8) or type(data["timeout"]) is not int
            or not 1 <= data["timeout"] <= 7200 or not isinstance(data["args"], list)
            or not all(isinstance(arg, str) and "\0" not in arg for arg in data["args"])
            or not isinstance(data["script"], str)
            or not re.fullmatch(r"[a-zA-Z0-9_][a-zA-Z0-9_.-]*\.py", data["script"])):
        raise ValueError("Expected a single ordinary Python filename, rank count and time limit")
    return data


def launch(root, assets, jobs, job, options):
    tree = (root.parents[1] / "public/baseline" if options["baseline"] else root / "workspace/project")
    scripts = root / "acceptance"
    for path in (assets, jobs, tree, scripts, scripts / "scripts" / options["script"]):
        if path.resolve(strict=True) != path or str(path).startswith("/tmp/"):
            raise ValueError(f"Invalid mount or script location {path.name}")
    output = job / "output"
    output.mkdir()
    n = options["ranks"]
    ids = settings()[:n or 8]
    env = {k: v for k, v in os.environ.items() if k in
           {"LANG", "LD_LIBRARY_PATH", "LIBRARY_PATH", "PYTHONPATH", "ASCEND_HOME_PATH",
            "ASCEND_OPP_PATH", "ASCEND_TOOLKIT_HOME", "ASCEND_AICPU_PATH", "ASCEND_TOOLKIT_LATEST_HOME",
            "HCCL_DETERMINISTIC", "HCCL_OP_EXPANSION_MODE", "HCCL_EXEC_TIMEOUT"}}
    # The isolated bootstrap runs with -S. Pass the original venv location explicitly.
    env.update(ASCEND_RT_VISIBLE_DEVICES=",".join(ids), RSI_PYTHON_PREFIX=sys.prefix,
               PATH=f"{sys.prefix}/bin:{sys.base_prefix}/bin:/usr/local/bin:/usr/bin:/usr/sbin:/bin:/sbin")
    box = Path(__file__).resolve().with_name("training_box.py")
    cmd = ["/usr/bin/unshare", "--mount", "--ipc", "--net", "--pid", "--fork", "--kill-child",
           "--mount-proc", sys.executable, "-I", "-S", str(box), str(jobs), str(tree),
           str(scripts), str(output), str(assets), options["script"], str(n), *options["args"]]
    with (job / "run.log").open("wb") as log:
        with lease(ids, int(os.environ.get("RSI_DEVICE_WAIT", "1200"))):
            proc = subprocess.Popen(cmd, cwd="/", env=env, stdin=subprocess.DEVNULL,
                                    stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
            try:
                return proc.wait(timeout=options["timeout"])
            finally:
                if proc.poll() is None:
                    os.killpg(proc.pid, signal.SIGKILL)
                    proc.wait()


def serve(root, assets, channel, jobs):
    # A single CLI session owns this tool. It never takes arbitrary shell commands.
    def stop(*_):
        raise SystemExit(0)

    signal.signal(signal.SIGTERM, stop)
    while True:
        for name in channel.iterdir():
            if not re.fullmatch(r"[a-f0-9]{20}\.json", name.name):
                continue
            job = jobs / name.stem
            if job.exists():
                continue
            job.mkdir(mode=0o700)
            try:
                opts = request(name)
                save(job / "command.json", opts)
                code = launch(root, assets, jobs, job, opts)
                result = {"exit": code}
            except Exception as exc:
                result = {"exit": 125, "error": str(exc)}
            save(job / "status.json", result)
        time.sleep(0.5)


if __name__ == "__main__":
    if Path(__file__).name == "npu.py" and sys.argv[1:2] == ["--serve"]:
        serve(*map(Path, sys.argv[2:]))
    else:
        sys.exit(client())
