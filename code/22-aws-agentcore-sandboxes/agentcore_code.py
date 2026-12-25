from bedrock_agentcore.tools.code_interpreter_client import code_session

with code_session("us-east-1") as ci:
    ci.upload_file("sales.csv", open("sales.csv").read())
    result = ci.execute_code(
        "import pandas as pd\n"
        "print(pd.read_csv('sales.csv').describe())")
    print(result)
