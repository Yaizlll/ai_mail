import subprocess
import sys

def build_wheel():
    subprocess.run([sys.executable, "-m", "build", "--wheel", "--outdir", "dist"], check=True)

if __name__ == "__main__":
    build_wheel()