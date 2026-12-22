"""T Trunk: logging. Every line carries a coordinate, so an error points at the exact leaf."""
import logging
import os
import sys

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s [%(name)s] %(message)s")


def get_logger(coordinate):
    """Each leaf passes its own coordinate: get_logger("B2.1/parse.py")."""
    return logging.getLogger(coordinate)


def where(err, node_id):
    """Coordinate of the deepest branch line that failed, e.g. B2.1/parse.py:to_cents:42."""
    spot, tb = node_id, err.__traceback__
    while tb:
        code, names = tb.tb_frame.f_code, tb.tb_frame.f_globals
        if (names.get("__name__") or "").startswith("branches."):
            package = sys.modules.get(names.get("__package__"))
            doc = (getattr(package, "__doc__", None) or node_id).split()
            spot = f"{doc[0]}/{os.path.basename(code.co_filename)}:{code.co_name}:{tb.tb_lineno}"
        tb = tb.tb_next
    return spot


def step(node_id, fn, *args, fallback=None):
    """Run one branch. If it fails, log the error at its coordinate and carry on with the fallback."""
    try:
        return fn(*args)
    except Exception as err:
        get_logger(where(err, node_id)).exception("%s failed, continuing with fallback %r", node_id, fallback)
        return fallback
