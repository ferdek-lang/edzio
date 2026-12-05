# Edzio - klient HTTP dla Ferdka. Testy: ferdek i cycu w PATH (albo FERDEK=..., CYCU=...), python3, curl.
FERDEK ?= ferdek
CYCU ?= cycu

test:
	@$(CYCU) > /dev/null
	@port=$$(mktemp "$${TMPDIR:-/tmp}/edzio_port.XXXXXX"); : > $$port; \
	  python3 tests/serwer.py $$port & pid=$$!; \
	  while [ ! -s $$port ]; do sleep 0.1; done; \
	  EDZIO_SERWER=http://127.0.0.1:$$(cat $$port) $(FERDEK) test tests; rc=$$?; \
	  kill $$pid; rm -f $$port; exit $$rc

.PHONY: test
