from pathlib import Path
LINE = "Every 40 seconds my phone plays the chorus of Total Eclipse of the Heart - I've turned it around bright eyes eleven times and now even the toaster flinches."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
