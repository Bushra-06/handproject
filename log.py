import math

N = 4096   # 12-bit LUT entries (0..4095)

with open("log10_lut.txt", "w") as f:
    for i in range(N):

        # Normalize input range to EXACT 0..1
        if i == 0:
            x = 0.0
        else:
            x = i / (N - 1)     # so last index = 1.0 exactly

        # Compute log10(x)
        if x == 0:
            val = -10.0         # clamp for FPGA
        else:
            val = math.log10(x)

        # Convert float to Q16.16
        q = int(val * (1 << 16))

        f.write(f"{i} => to_signed({q}, 32),\n")

print("Generated log10_lut.txt with correct normalized values.")
