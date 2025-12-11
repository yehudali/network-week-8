def build_messege(*maseges):
    out = ""
    for m in maseges:
        if m:
            out += f"\n{maseges}\n"

    return out
