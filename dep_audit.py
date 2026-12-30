import ast
import sys
from typing import Any, Dict, List, Optional

def audit_dependencies(code: str, declared_deps: Optional[List[str]] = None) -> Dict[str, Any]:
    src = str(code or "")
    if not src.strip():
        return {"ok": False, "error": "empty_code"}
    try:
        tree = ast.parse(src)
    except SyntaxError as exc:
        return {"ok": False, "error": f"syntax_error: {exc}"}
    stdlib = set(getattr(sys, "stdlib_module_names", set()))
    declared = {str(d).strip().lower().replace("-", "_") for d in (declared_deps or []) if str(d or "").strip()}
    stdlib_used, declared_used, undeclared = set(), set(), set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = str(alias.name or "").split(".")[0]
                if not root: continue
                (stdlib_used if root in stdlib else (declared_used if root.lower().replace("-", "_") in declared else undeclared)).add(root)
        elif isinstance(node, ast.ImportFrom) and int(getattr(node, "level", 0) or 0) == 0:
            root = str(node.module or "").split(".")[0]
            if not root: continue
            (stdlib_used if root in stdlib else (declared_used if root.lower().replace("-", "_") in declared else undeclared)).add(root)
    return {"ok": True, "stdlib_imports": sorted(stdlib_used), "declared_imports": sorted(declared_used), "undeclared_imports": sorted(undeclared), "clean": len(undeclared) == 0}
