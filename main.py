from pathlib import Path
LINE = "Bon Iver's 'Holocene' - I skip the first minute so 'I can see for miles' lands as the streetlights come on; three winters, same loop, and the left earcup crackles on 'miles'."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
