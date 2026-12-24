import argparse, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from contactmanagercli.analyzers import ContactBook
from contactmanagercli.factories import create_category_filter, create_name_search, create_email_domain_filter, create_pipeline
from contactmanagercli.pipeline import Pipeline
from contactmanagercli.logger import setup_logging

def build_parser():
    parser = argparse.ArgumentParser(description="Система управления контактами")
    parser.add_argument("-i", "--input", required=True, help="Входной файл JSON/CSV")
    parser.add_argument("-o", "--output", default="data/output.json", help="Выходной файл JSON/CSV")
    parser.add_argument("-m", "--mode", choices=("process", "analyze", "stats"), default="process", help="Режим работы программы")
    parser.add_argument("-v", "--verbose", action="store_true", help="Подробное логирование")
    parser.add_argument("-c", "--category", help="Фильтр по категории")
    parser.add_argument("-s", "--search", help="Поиск по имени")
    parser.add_argument("-d", "--domain", help="Фильтр по домену email")
    return parser

def load_book(path):
    if path.suffix.casefold() == ".json": return ContactBook.from_json(path)
    if path.suffix.casefold() == ".csv": return ContactBook.from_csv(path)
    raise ValueError("Поддерживаются только .json и .csv")

def main(argv=None):
    args = build_parser().parse_args(argv)
    logger = setup_logging(ROOT / "data" / "app.log", args.verbose)
    source, destination = Path(args.input), Path(args.output)
    try:
        if not source.exists() or source.is_dir():
            logger.error("Входной файл не найден или путь является каталогом: %s", source); return 1
        filters = []
        if args.category: filters.append(create_category_filter(args.category))
        if args.search: filters.append(create_name_search(args.search))
        if args.domain: filters.append(create_email_domain_filter(args.domain))
        if args.mode == "process":
            if source.suffix.lower() == ".csv":
                book = ContactBook.from_csv(source)
            else:
                book = ContactBook.from_json(source)

            pipeline = Pipeline(filters)
            result = pipeline.process(book.contacts)

            result.sort(key=lambda contact: contact["name"])

            processed_book = ContactBook(result)
            processed_book.export(destination)
            logger.info("Обработано контактов: %d", len(result))
        else:
            book = load_book(source)
            if filters: book = book(create_pipeline(filters))
            if args.mode == "analyze":
                logger.info("Контактов: %d; дубликатов: %d", len(book), len(book.find_duplicates()))
                logger.info("По категориям: %s", {k: len(v) for k, v in book.group_by_category().items()})
            else:
                stats = book.count_email_domains()
                if args.domain: logger.info("Домен %s: %d", args.domain, stats.get(args.domain.casefold().lstrip("@"), 0))
                else: logger.info("Количество по доменам: %s", stats)
            book.export(destination)
        return 0
    except (IsADirectoryError, FileNotFoundError, OSError) as error:
        logger.error("Ошибка файловой системы: %s", error)
        return 1
    except(PermissionError) as error:
        logger.error("Ошибка доступа: %s", error)
        return 2
    except (ValueError, TypeError) as error:
        logger.error("Некорректные данные: %s", error)
        return 3

if __name__ == "__main__":
    sys.exit(main())
