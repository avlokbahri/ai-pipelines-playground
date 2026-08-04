from __future__ import annotations

from config import get_settings
from graph.graph import compile_graph


def main() -> None:
    settings = get_settings()
    graph = compile_graph(settings)
    print(graph)


if __name__ == "__main__":
    main()
