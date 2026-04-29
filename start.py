import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).parent
APIS = [
    {"dir": ROOT / "api-usuarios", "port": 8001},
    {"dir": ROOT / "api-produtos",  "port": 8002},
    {"dir": ROOT / "bff-web",       "port": 8083},
    {"dir": ROOT / "bff-mobile",    "port": 8084},
]


def python_bin(venv_dir: Path) -> Path:
    win = venv_dir / "Scripts" / "python.exe"
    return win if win.exists() else venv_dir / "bin" / "python"


def setup(api_dir: Path):
    venv_dir = api_dir / "venv"
    if not venv_dir.exists():
        print(f"Creating venv: {api_dir.name}")
        venv.create(venv_dir, with_pip=True)
    subprocess.run(
        [python_bin(venv_dir), "-m", "pip", "install", "-q", "-r", api_dir / "requirements.txt"],
        check=True,
    )


def main():
    for api in APIS:
        setup(api["dir"])

    print("\nStarting APIs...")
    for api in APIS:
        print(f"  {api['dir'].name:<20} → http://localhost:{api['port']}/docs")
    print()

    processes = [
        subprocess.Popen(
            [python_bin(api["dir"] / "venv"), "-m", "uvicorn", "src.app:app",
             "--port", str(api["port"]), "--reload"],
            cwd=api["dir"],
        )
        for api in APIS
    ]

    try:
        for p in processes:
            p.wait()
    except KeyboardInterrupt:
        print("\nShutting down...")
        for p in processes:
            p.terminate()


if __name__ == "__main__":
    main()
