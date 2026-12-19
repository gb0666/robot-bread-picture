import os
import shutil

def main():
    # The entry picture ships in this repo; copy it to the output dir
    # so the judge sees exactly the 1024x1024 PNG we entered.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))

if __name__ == "__main__":
    main()
