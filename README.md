# URL Encoder/Decoder

A simple CLI utility for percent-encoding and decoding strings, ensuring they are safe for URLs.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Standard Encoding**: Converts unsafe characters to `%XX` format.
*   **Plus Mode**: Supports `application/x-www-form-urlencoded` (spaces as `+`).
*   **Zero Dependencies**: Uses Python's standard `urllib`.

## Usage

```bash
python run_encoder.py [command] [text]
```

### Commands

*   `encode`: Encode a string.
*   `decode`: Decode a string.

### One-Liners

**Encode Normal**
```bash
python run_encoder.py encode "Hello World!"
# Output: Hello%20World%21
```

**Encode with Plus**
```bash
python run_encoder.py encode "Hello World!" --plus
# Output: Hello+World%21
```

**Decode**
```bash
python run_encoder.py decode "Hello%20World%21"
# Output: Hello World!
```

## Requirements

*   Python 3.x

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
