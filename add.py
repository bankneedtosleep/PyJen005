"""โปรแกรมบวกเลขสองจำนวน สำหรับโปรเจกต์ PyJen005 (s6752410005)"""


def add(a, b):
    """คืนค่าผลบวกของตัวเลขสองจำนวน"""
    return float(a) + float(b)


def main():
    import sys

    if len(sys.argv) == 3:
        print(add(sys.argv[1], sys.argv[2]))
        return

    print("โปรแกรมบวกเลข")
    first = float(input("ตัวเลขที่ 1: "))
    second = float(input("ตัวเลขที่ 2: "))
    print(f"ผลลัพธ์: {add(first, second)}")


if __name__ == "__main__":
    main()
