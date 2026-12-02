import os

# One line, 125 chars: same formula H2O, different fate by source.
LINE = "Tidak \u2014 semua air sama-sama H\u2082O, tapi air mineral lahir di pegunungan, air keran lahir di pipa; sama rumusnya, beda nasibnya."

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
