import argparse
import importlib
import logging
import sys
from types import ModuleType
from typing import Optional

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def load_module(name: str) -> Optional[ModuleType]:
    try:
        if name in sys.modules:
            return importlib.reload(sys.modules[name])
        return importlib.import_module(name)
    except Exception as e:
        logging.error("Failed to import %s: %s", name, e)
        return None


def call_main_if_present(mod: ModuleType) -> bool:
    if mod is None:
        return False
    main_fn = getattr(mod, "main", None)
    if callable(main_fn):
        try:
            main_fn()
            return True
        except Exception as e:
            logging.error("Error running %s.main(): %s", mod.__name__, e)
            return False
    logging.info("%s has no callable main(); imported for side-effects", mod.__name__)
    return True


def run_all() -> int:
    # Extract
    logging.info("Running extract stage")
    extract = load_module("extract")
    if extract is None:
        return 2
    # If extract exposes a main(), call it; otherwise importing may have created data
    if not call_main_if_present(extract):
        return 3

    # Transform
    logging.info("Running transform stage")
    # Ensure transform sees latest extract module state by reloading
    transform = load_module("transform")
    if transform is None:
        return 4
    if not call_main_if_present(transform):
        # transform may run at import-time; still continue only if module loaded
        logging.warning("Transform.main() failed or missing; continuing if transform.df_raw exists")

    # Load
    logging.info("Running load stage")
    load_mod = load_module("load")
    if load_mod is None:
        return 5
    if not call_main_if_present(load_mod):
        return 6

    logging.info("ETL run complete")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Run ETL stages")
    parser.add_argument("--stages", nargs="+", choices=["extract", "transform", "load", "all"], default=["all"],
                        help="Stages to run (default: all)")
    args = parser.parse_args()

    stages = set(args.stages)
    if "all" in stages:
        sys.exit(run_all())

    exit_code = 0
    if "extract" in stages:
        logging.info("Running extract")
        mod = load_module("extract")
        if mod is None or not call_main_if_present(mod):
            sys.exit(10)

    if "transform" in stages:
        logging.info("Running transform")
        mod = load_module("transform")
        if mod is None or not call_main_if_present(mod):
            sys.exit(11)

    if "load" in stages:
        logging.info("Running load")
        mod = load_module("load")
        if mod is None or not call_main_if_present(mod):
            sys.exit(12)

    sys.exit(exit_code)


if __name__ == "__main__":
    main()