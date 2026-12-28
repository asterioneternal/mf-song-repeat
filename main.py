from pathlib import Path
LINE = "Aphex Twin's 'Avril 14th' - ninety seconds of piano, but you rewound the last four notes so many times the neighbors think we broke the doorbell."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
