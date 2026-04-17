from yt_reports_cli.entrypoints.dependencies import get_generate_report_use_case


def main() -> None:
    try:
        use_case = get_generate_report_use_case()
        use_case.run()
    except FileNotFoundError as e:
        print(f"Ошибка\nФайл {e} не найден")
    except ValueError as e:
        print(f"Ошибка\nНеизвестный отчет: {e}")


if __name__ == "__main__":
    main()
