from hrm import HRM

def test_busy_mail_room():
    size_ver = HRM.parse('src/year-02-size.asm')
    speed_ver = HRM.parse('src/year-02-speed.asm')

    inbox_data = [1,5,"X", 0, -2]
    expected_outbox = [1,5,"X", 0, -2]

    size_result = size_ver(inbox_data)
    speed_result = speed_ver(inbox_data)

    assert size_result == expected_outbox, f"Size version failed! Got {size_result}"
    assert speed_result == expected_outbox, f"Speed version failed! Got {speed_result}"

    # size_steps = len(size_result.history)
    # speed_steps = len(speed_result.history)

    # print(f"✅ Both versions passed output verification!")
    # print(f"📊 Size Version: {size_steps} steps")
    # print(f"🚀 Speed Version: {speed_steps} steps")
    
    # Logic check: Speed version should technically be lower (better)
    # if speed_steps < size_steps:
    #     print(f"✨ Optimization successful! Saved {size_steps - speed_steps} steps.")
    # else:
    #     print("⚠️ Speed version is not actually faster than the size version.")

if __name__ == "__main__":
    test_busy_mail_room()

