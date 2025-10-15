import ast
import os

def find_unused_variables(base_dir='.'):
    for root, _, files in os.walk(base_dir):
        for f in files:
            if f.endswith('.py'):
                path = os.path.join(root, f)
                with open(path, encoding='utf-8') as file:
                    try:
                        tree = ast.parse(file.read(), filename=path)
                    except SyntaxError:
                        continue

                assigned = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
                used = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}

                unused = assigned - used
                if unused:
                    print(f"⚠️ {path} -> Unused variables: {', '.join(sorted(unused))}")

if __name__ == "__main__":
    find_unused_variables()
