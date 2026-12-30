import subprocess
import sys
from pathlib import Path

base = Path(__file__).resolve().parent.parent
for name in ("simple", "dynamic"):
    playbook = "generated/" + name + ".yml"
    subprocess.run([sys.executable, "scripts/generate.py", name], cwd=base, check=True)
    subprocess.run(["ansible-playbook", playbook, "--syntax-check"], cwd=base, check=True)
    subprocess.run(["ansible-playbook", playbook, "--check", "-K"], cwd=base, check=True)
    if input("Executer reellement " + name + " ? [oui/non] ") == "oui":
        subprocess.run(["ansible-playbook", playbook, "-K"], cwd=base, check=True)

