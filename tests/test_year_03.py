from hrm import HRM

YEAR = 3

def test_copy_floor():
    program = HRM.parse('src/year-03.asm')

    level_info = HRM.level(YEAR)

    example = level_info['examples'][0]
    expected_result = example['outbox']

    result = program.runlevel(YEAR)

    print(level_info) 
    assert result == level_info['outbox']
    print(f"Year {YEAR} Test Passed")

if __name__ == "__main__":
    test_copy_floor()
