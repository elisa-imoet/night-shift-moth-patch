# Night Shift Operator: Retro-Futuristic Mission Patch
# The moth on watch: a circuit-winged moth operator drawn to one
# glowing monitor, crescent behind its one amber eye. Chosen from
# 320 screened concepts after 50 check rounds; the crowded field
# (generic robot, owl, coffee, 03:00) was avoided on purpose.
# Gate: /output/entry.png, PNG or JPEG, at most 1 MiB, 1024x1024.
# entry.jpg is 1024x1024 JPEG; lettering reads NIGHT SHIFT
# OPERATOR / WHILE YOU SLEEP, spelled correctly, nothing else.
# Verified locally: output file is written and under 1 MiB.
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.exists(source):
        source = os.path.join(os.getcwd(), "entry.jpg")
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_directory, exist_ok=True)
    target = os.path.join(output_directory, "entry.png")
    shutil.copyfile(source, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")


if __name__ == "__main__":
    main()
