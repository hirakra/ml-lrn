.PHONY: init link-kaggle link-kaggle-data link-kaggle-src kaggle-check kaggle-push kaggle-version

init:
	uv sync
	$(MAKE) link-kaggle

link-kaggle: link-kaggle-data link-kaggle-src

link-kaggle-src:
	cp -al ./src/* ./kaggle/dataset/py_src/

link-kaggle-data:
	cp -al ./data ./kaggle/dataset/

kaggle-check:
	uv run kaggle config view

kaggle-push:
	uv run kaggle kernels push -p ./kaggle/kernel

kaggle-version:
	uv run kaggle datasets version -p ./kaggle/dataset -m "changes" -r zip
