"""Verify models on Modal CPUs. The job directory holds this file as job.py plus kernel.py, claims.py,
lattice.py, verify.py and jobs.json ({"batches": [[instance, ...], ...], "seconds", "max_states", "gb"}).
Only worker-written models and public OEIS text go up; containers hold no secrets and have no network."""
import json, os, subprocess
import modal

app = modal.App("hardin-census")
URL = "https://downloads.python.org/pypy/pypy3.11-v7.3.20-linux64.tar.bz2"
image = (modal.Image.micromamba(python_version="3.11").micromamba_install("barvinok", channels=["conda-forge"]).apt_install("curl", "bzip2")
         .run_commands("mkdir -p /opt/pypy && curl -sSfL %s | tar xj -C /opt/pypy --strip-components=1" % URL)
         .add_local_file("kernel.py", "/w/kernel.py").add_local_file("claims.py", "/w/claims.py").add_local_file("lattice.py", "/w/lattice.py").add_local_file("verify.py", "/w/verify.py"))
CFG = json.load(open("cfg.json")) if os.path.exists("cfg.json") else {"gb": 4, "timeout": 1800, "containers": 90}


@app.function(image=image, cpu=0.5, memory=(1024, (CFG["gb"] + 1) * 1024), timeout=CFG["timeout"], max_containers=CFG["containers"], block_network=True,
              retries=0)
def batch(job):
    try:
        p = subprocess.run(["/opt/pypy/bin/pypy3", "/w/verify.py", "-"], input=json.dumps(job), capture_output=True, text=True,
                           timeout=CFG["timeout"] - 30, env=dict(os.environ, ISCC="/opt/conda/bin/iscc"))
        out, err = p.stdout, p.stderr[-300:]
    except subprocess.TimeoutExpired as e:
        out, err = (e.stdout or b"").decode(), "batch time limit"
    rows = []
    for l in out.splitlines():
        try:
            rows.append(json.loads(l))
        except ValueError:
            pass
    got = {r["id"] for r in rows}
    return rows + [{"id": i["id"], "status": "timeout", "why": "verifier ended: " + err} for i in job["instances"] if i["id"] not in got]


@app.local_entrypoint()
def main():
    J = json.load(open("jobs.json"))
    jobs = [dict(instances=b, seconds=J["seconds"], max_states=J["max_states"], gb=J["gb"]) for b in J["batches"]]
    os.makedirs("relay-out", exist_ok=True)
    n = 0
    with open("relay-out/results.jsonl", "w") as f:
        for rows in batch.map(jobs, order_outputs=False, return_exceptions=True):
            if isinstance(rows, Exception):
                print("batch failed:", repr(rows)[:200], flush=True)
                continue
            for r in rows:
                f.write(json.dumps(r) + "\n")
            f.flush()
            n += 1
            if n % 25 == 0:
                print(n, "of", len(jobs), flush=True)
    print("done", n, "of", len(jobs))
