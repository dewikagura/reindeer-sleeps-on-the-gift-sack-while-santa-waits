# Santa's reindeer, caught napping on the job: harness half on,
# gift sack for a pillow, sleigh loaded and waiting in the moonlit snow.
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(HERE, "output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "scene.jpg"), os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
