from hrm import HRM
import os
import glob

def test_all_solutions():
    asm_files = glob.glob('src/*asm')

    if not asm_files:
        print("📭 No assembly files found in src/")
        return

    print(f"{'FILE':<20} | {'STATUS':<8} | {'SIZE':<8} | {'SPEED':<8}")
    print("-" * 60)

    for path in sorted(asm_files):
        filename = os.path.basename(path)

        try:
            level_id = int(filename.split('-')[1].split('.')[0].replace('year', ''))
        except (IndexError, ValueError):
            continue

        with open(path, 'r') as f:
            asm_code = f.read()

        try:
            program = HRM.parse(asm_code)
            level_info = HRM.level(level_id)
            examples = enumerate(level_info['examples'])
            print(level_info)
            
            for ex, example in examples:
               result = program.runlevel(level_id, ex)
               print(result)
               print(example)
               steps = len(list(program.iter(example['inbox'], level_info['floor'])))
               # print(program)
               size = len(program.prog)
               #
               is_correct = result == example['outbox']
               size_ok = size <= level_info['challenge']['size']
               seep_ok = steps <= level_info['challenge']['speed']
               #
               status = " PASS" if is_correct else " FAIL"
               size_str = f"{size}/{level_info['challenge']['size']}"
               speed_str = f"{steps}/{level_info['challenge']['speed']}"
               #
               print(f"{filename:<20} | {status:<8} | {size_str:<8} | {speed_str:<8}")

        except Exception as e:
            print(f"{filename:<20} | ERROR: {str(e)}")


if __name__ == "__main__":
    test_all_solutions()
