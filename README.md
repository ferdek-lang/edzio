# Edzio

A simple HTTP client for [Ferdek](https://github.com/ferdek-lang/ferdek). Uses `curl` underneath (so HTTPS
works); bodies and headers go through temporary files and shell quoting - nothing in them runs as a command.

## Install

With [Cycu](https://github.com/ferdek-lang/cycu): `cycu dodaj edzio`.

## Usage

```ferdek
CO JEST KURDE
O KOGO MOJE PIĘKNE OCZY WIDZĄ edzio

CYCU PRZYNIEŚ NO odp
TO NIE SĄ TANIE RZECZY W MORDĘ JEŻA edzio_get("https://api.github.com/repos/ferdek-lang/ferdek")
PANIE SENSACJA REWELACJA odp["status"]
PANIE SENSACJA REWELACJA W MORDĘ JEŻA edzio_json(odp)["full_name"]

RYM CYM CYM szafka albo tablica idzie jako JSON, tekst - jak jest
W MORDĘ JEŻA edzio_post("https://example.com/piwa", W MORDĘ JEŻA OTWÓRZ SZAFKĘ("ile", 6))
MOJA NOGA JUŻ TUTAJ NIE POSTANIE
```

| Function | |
|---|---|
| `edzio_get(url)`, `edzio_head(url)`, `edzio_delete(url)` | |
| `edzio_post(url, tresc)`, `edzio_put(...)`, `edzio_patch(...)` | text as is; a map or array as JSON |
| `edzio_zapytanie(metoda, url, opcje)` | everything else, see below |
| `edzio_json(odp)` | the body parsed as JSON |
| `edzio_naglowek(odp, nazwa)` | a response header, any letter case |
| `edzio_sprawdz(odp)` | throws `HTTP 404 z <url>` unless the status is 2xx, returns `odp` |
| `edzio_koduj(tekst)`, `edzio_adres(url, parametry)` | percent-encoding, query strings |

A response is a map: `status` (number), `ok` (2xx), `naglowki` (names in lower case), `tresc` (text),
`adres` (the final address after redirects). A 4xx or 5xx status is a normal response; a network error
(no connection, timeout, bad address) throws `Edzio nie doszedł do <url>: <reason>`.

Options of `edzio_zapytanie` (a map, all optional):

| Option | |
|---|---|
| `naglowki` | map name -> value |
| `parametry` | map appended to the address as `?a=1&b=2` (encoded) |
| `tresc` | text body |
| `json` | value sent as JSON (`Content-Type: application/json`) |
| `formularz` | map sent as `application/x-www-form-urlencoded` |
| `czas` | timeout in seconds (default 30) |
| `przekierowania` | `GÓWNO PRAWDA` - do not follow 3xx (followed by default) |

```ferdek
W MORDĘ JEŻA edzio_zapytanie("GET", "https://example.com/szukaj", W MORDĘ JEŻA OTWÓRZ SZAFKĘ(
    "parametry", W MORDĘ JEŻA OTWÓRZ SZAFKĘ("q", "piwo z sokiem"),
    "naglowki", W MORDĘ JEŻA OTWÓRZ SZAFKĘ("Authorization", "Bearer ..."),
    "czas", 5))
```

Not yet: an HTTP server (Ferdek has UDP sockets only), streaming large downloads.

## Layout and tests

`edzio.ferdek` imports `edzio/powloka` (shell, temp files), `edzio/adres`, `edzio/zapytanie` and
`edzio/odpowiedz`. `make test` starts `tests/serwer.py` (an echo server) and runs `tests/edzio_test.ferdek`
(BABKA, fetched by `cycu`); needs `ferdek`, `cycu`, `python3`, `curl`.
