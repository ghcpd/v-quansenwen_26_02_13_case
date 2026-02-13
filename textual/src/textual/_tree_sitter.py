from __future__ import annotations

try:
    from tree_sitter import Language, Parser, Tree, Query
    from tree_sitter_language_pack import get_language, get_parser

    TREE_SITTER = True
except ImportError:
    TREE_SITTER = False
