from hrm import HRM

def test_mail_room():
    program = HRM.parse('src/year-01.asm')

    inbox_data = [10, "A", 20]
    expected_outbox = [10, "A", 20]

    result = program(inbox_data)

    assert result == expected_outbox
    print("Year 01 Test Passed")

if __name__ == "__main__":
    test_mail_room()
