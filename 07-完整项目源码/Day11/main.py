from measurement import is_qualified

def main():
    lower = 9.95
    upper = 10.05

    values = [
        9.94,
        9.95,
        10.00,
        10.05,
        10.06
    ]

    for value in values:

        qualified = is_qualified(
            value,
            lower,
            upper
        )

        result = "合格" if qualified else "不合格"

        print(f"{value:.2f} mm：{result}")

if __name__ == "__main__":
    main()
