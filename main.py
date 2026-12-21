"""Copy the predicted.gg bind file to /output for make.fun intake."""
import os, shutil
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PREDICTED.json")
    shutil.copyfile(src, os.path.join(out, "PREDICTED.json"))
    print("PREDICTED.json copied to", out)
if __name__ == "__main__":
    main()
