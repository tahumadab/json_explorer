run:
	poetry run pyinstaller --onefile json_explorer.py
	cp dist/json_explorer ~/.local/bin/