from e2b_code_interpreter import Sandbox   # pip install e2b-code-interpreter

with Sandbox.create() as sbx:
    sbx.run_code("import pandas as pd\ndf = pd.DataFrame({'x': [1, 2, 3]})")
    execution = sbx.run_code("df['x'].sum()")   # df is still defined
    print(execution.text)                          # 6
