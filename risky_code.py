def test_function():
    # No docstring (Error AST001)
    try:
        x = 1
    except:
        pass # Empty except block (Error AST004)
