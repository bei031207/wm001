from langchain_tools import ask_fruit_price, calculate, write_python,write_code
from langchain_openai.chat_models.base import BaseChatOpenAI
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver



# 1.创建聊天功能
llm = BaseChatOpenAI(
    model_name = 'deepseek-chat',
    openai_api_key = 'sk-9cc79d17dec3438e92ef90db423e20c1',
    openai_api_base = 'https://api.deepseek.com',
)
# 2.创建智能体agent
agent = create_react_agent(                 # 创建一个带有Cot的agent，把llm和工具传入
    model = llm,                              # 聊天模型
    tools = [ask_fruit_price, calculate, write_python, write_code],   # 工具列表
    
)
# 3.构建用户输入
query = '帮我生成一份python代码，要求该代码可以运行，并保存到本地'    # 用户输入
message = {'role':'user','content':query}                   # 用户消息
messages = {'messages': [message]}                          # 消息
result = agent.stream(messages,stream_model = 'values')     # agent智能体处理消息
# 4.输出结果
# for i,res in enumerate(result):
#     print('第{}条消息: {}'.format(i+1, res["agent"]["messages"][-1].content))

# 4. 输出结果（修改后）
for i,res in enumerate(result):
    # 先检查'res'中是否有'agent'键，以及后续的嵌套结构是否存在
    if "agent" in res and "messages" in res["agent"] and len(res["agent"]["messages"]) > 0:
        print('第{}步: {}'.format(i+1, res["agent"]["messages"][-1].content))
    else:
        # 可选：打印中间过程的其他信息，或忽略
        # print("中间处理中...", res)  # 用于调试查看中间结构
        pass



