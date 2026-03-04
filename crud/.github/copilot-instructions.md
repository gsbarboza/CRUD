<!-- Copilot instructions tailored for this small Flask + sqlite CRUD service -->
# Copilot guidance — Product CRUD service

This repository is a minimal Flask-based product CRUD service. Use these notes to make targeted, small edits that follow existing patterns.

- **Big picture:** HTTP requests hit [src/app.py](src/app.py), which calls `ProductService` in [src/services/product.py](src/services/product.py). `ProductService` delegates persistence to `ProductStorage` in [src/storage/product.py](src/storage/product.py). `ProductModel` (schema & serialization) lives in [src/models/product.py](src/models/product.py).

- **Primary data flow:** request -> `app` handlers -> `ProductService` -> `ProductStorage` -> sqlite file `products-database.sqlite`.

- **Files to edit for feature work:**
  - Handlers & API contract: [src/app.py](src/app.py)
  - Business rules: [src/services/product.py](src/services/product.py)
  - Persistence schema & queries: [src/storage/product.py](src/storage/product.py)
  - Data model (serialization): [src/models/product.py](src/models/product.py)

- **Key conventions & patterns (do not change without reason):**
  - Methods use these exact names/signatures: `insert(prod: ProductModel) -> int`, `get() -> list`, `getById(id:int) -> ProductModel`. Keep them consistent across service/storage.
  - `ProductModel` is expected to expose `toJson()` and `toDict()` (service and app call these). Implement `toDict()` if adding fields.
  - Logging: `logging` is configured in [src/app.py](src/app.py) to write to `logs/products-service.log`. Use the same logger calls (`logging.debug`, `logging.error`) and include context tags like `[PRODUCT-SERVICE]` or `[PRODUCT-STORAGE]`.
  - Errors: services typically log full tracebacks (`traceback.format_exc()`) and either return a safe value or re-raise (storage re-raises). Follow that pattern.
  - Database file: sqlite uses `products-database.sqlite` and `sqlite3.connect(..., check_same_thread=False)` in storage. Keep the file-path usage relative to repo root unless changing deployment packaging.

- **Observable TODO markers:** The codebase includes `# TODO` in most methods — implement these in the matching layer (model -> service -> storage). For example, implement `ProductModel.toDict()` then use it in storage insert/select and service methods.

- **Running and debugging (what works now / what to expect):**
  - The project lists dependencies in `requirements.txt` (`db-sqlite3`, `flask`). Ensure a Python venv and `pip install -r requirements.txt` before running.
  - The `app.py` file defines routes but does not call `app.run()`; run the app with Flask CLI from the repo root:

```bash
python3 -m pip install -r requirements.txt
python3 -m flask --app src.app run
```

  - Ensure `logs/` directory exists before starting, since logging writes to `logs/products-service.log`.

- **Examples from code to mirror when editing:**
  - Storage uses sqlite: `sqlite3.connect("products-database.sqlite", check_same_thread=False)` (do not change `check_same_thread=False` unless aware of threading implications).
  - Service logging example: `logging.debug(f"[PRODUCT-SERVICE] Insert Product: {prod.toJson()}")` — preserve this style for traceability.
  - API response helper: `makeResponse(msg, args={})` in [src/app.py](src/app.py) is used to form JSON responses; reuse it in new handlers.

- **Small, safe pull-request guidance for Copilot:**
  - Implement one small TODO at a time (e.g., add `toDict()` to `ProductModel`, verify `insert` path end-to-end). Add/modify tests or a short `curl` example in the PR description to demonstrate behavior.
  - Avoid changing method names or public signatures. If you must, update all three layers (app/service/storage) together.

If any of these areas are unclear or you want the instructions expanded with concrete code templates (e.g., a sample `toDict()` or `CREATE TABLE` DDL), tell me which part to expand.
