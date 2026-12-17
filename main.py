"""Decode MIPS32 instruction fields and resolve PC-relative branch destinations."""
import argparse
import json
from pathlib import Path
def analyze(words, pc):
    report = []
    for word in words:
        w = int(word,16)
        if not 0<=w<2**32:
            raise ValueError("Word must fit 32 bits")
        op = w>>26
        entry = dict(pc=pc,opcode=op)
        if op in (2,3):
            entry.update(format="J",target=((pc+4)&0xf0000000)|((w&0x3ffffff)<<2))
        else:
            entry.update(rs=(w>>21)&31,rt=(w>>16)&31)
            if op==0:
                entry.update(format="R",rd=(w>>11)&31,shamt=(w>>6)&31,funct=w&63)
            else:
                imm = (w&65535)-(65536 if w&32768 else 0)
                entry.update(format="I",signed_imm=imm,raw_imm=w&65535)
                if op in (4,5,6,7):
                    entry["target"] = (pc+4+4*imm)&0xffffffff
        report.append(entry)
        pc = (pc+4)&0xffffffff
    return report


EXAMPLE = {'words': ['11090002', '012a4020'], 'pc': 4096}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output[0]["target"] == 4108 and output[1]["rd"] == 8):
        raise AssertionError(output)
    print("Reference case passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Input JSON file")
    parser.add_argument("--test", action="store_true", help="Check reference case")
    parser.add_argument("--example", action="store_true", help="Print example input")
    args = parser.parse_args()
    if args.test:
        return self_test()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8")) if args.file else EXAMPLE
        value = data if args.example else analyze(**data)
        print(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
