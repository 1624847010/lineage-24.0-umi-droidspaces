import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Check the ROM vendor modules against a kernel build.")
    parser.add_argument("manifest", type=Path)
    parser.add_argument("symvers", type=Path)
    parser.add_argument("kernel_release", type=Path)
    args = parser.parse_args()

    modules = json.loads(args.manifest.read_text(encoding="utf-8"))["modules"]
    if not modules:
        raise SystemExit("The ROM module manifest is empty")
    release = args.kernel_release.read_text(encoding="utf-8").strip()
    symbols = {}
    for row in args.symvers.read_text(encoding="utf-8").splitlines():
        crc, name, *_ = row.split()
        symbols[name] = int(crc, 16)

    compatible = True
    for module, details in modules.items():
        expected_release = details["vermagic"].split()[0]
        release_matches = release == expected_release
        if not release_matches:
            print(f"{module}: kernel release {release}, expected {expected_release}")
        expected = details["versions"]
        if "module_layout" not in expected:
            raise SystemExit(f"{module}: missing module_layout in the ROM module manifest")
        mismatches = []
        for name, expected_crc in expected.items():
            actual = symbols.get(name)
            if actual != int(expected_crc, 16):
                actual_crc = f"0x{actual:08x}" if actual is not None else "missing"
                mismatches.append(f"  {name}: {actual_crc}, expected {expected_crc}")
        print(f"{module}: {len(expected) - len(mismatches)}/{len(expected)} symbol versions match")
        for mismatch in mismatches:
            print(mismatch)
        compatible = compatible and release_matches and not mismatches
    return 0 if compatible else 1


if __name__ == "__main__":
    raise SystemExit(main())
