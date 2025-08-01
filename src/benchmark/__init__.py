import importlib
from src.benchmark.dataset import Dataset, Item


def get_dataset(name: str) -> Dataset:
    if name == "gsm8k":
        from src.benchmark.gsm8k import get_gsm8k
        return get_gsm8k()
    elif name == "math":
        from src.benchmark.competition_math import get_math
        return get_math()
    elif name == "aime":
        from src.benchmark.aime import get_aime
        return get_aime()
    elif name == "bbh":
        from src.benchmark.bbh import get_bbh
        return get_bbh()
    elif name == "multiarith":
        from src.benchmark.multiarith import get_multiarith
        return get_multiarith()
    elif name == "svamp":
        from src.benchmark.svamp import get_svamp
        return get_svamp()
    elif name == "o1case":
        from src.benchmark.o1cases import get_o1case
        return get_o1case()
    elif name == "zebra_grid":
        from src.benchmark.zebra import get_zebra_grid
        return get_zebra_grid()
    elif name == "zebra_mc":
        from src.benchmark.zebra import get_zebra_mc
        return get_zebra_mc()
    else:
        try:
            module_name = f"src.benchmark.{name}"
            module = importlib.import_module(module_name)
            dataset = getattr(module, f"get_{name}")()
            return dataset
        except Exception as e:
            print(e)
            raise ValueError(f"fail to load dataset {name}") from e
