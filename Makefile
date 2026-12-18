.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1842 demo
grafico:
	./bin/ara1842 grafico assets/grafico.svg
serve:
	./bin/ara1842 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1842 grafico /tmp/ara1842-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1842-grafico-check.svg
	./bin/ara1842 demo > /dev/null
	./bin/ara1842 calculate exemplo/fare.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
