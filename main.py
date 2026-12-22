"""Entrypoint: copy PREDICTED.json to /output/PREDICTED.json (make.fun harness)."""
import os, shutil

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "PREDICTED.json"),
                    "/output/PREDICTED.json")
